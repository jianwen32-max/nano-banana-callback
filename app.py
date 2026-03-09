"""
KIE.AI Nano Banana 2 回调接收服务器
部署到 Railway/Vercel 等免费云服务
"""

from flask import Flask, request, jsonify
import requests
import base64
import os
from datetime import datetime
import json

app = Flask(__name__)

# 配置
OUTPUT_DIR = "/tmp/nanobanana_images"
os.makedirs(OUTPUT_DIR, exist_ok=True)

@app.route('/')
def home():
    """健康检查"""
    return jsonify({
        "status": "running",
        "service": "Nano Banana 2 Callback Receiver",
        "timestamp": datetime.now().isoformat()
    })

@app.route('/api/callback', methods=['POST'])
def callback():
    """接收KIE.AI的异步回调"""
    try:
        # 获取回调数据
        data = request.get_json()

        # 打印日志
        print("=" * 60)
        print(f"收到回调: {datetime.now().isoformat()}")
        print("=" * 60)
        print(f"数据: {json.dumps(data, indent=2, ensure_ascii=False)}")

        # 保存原始数据
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        raw_data_path = os.path.join(OUTPUT_DIR, f"callback_{timestamp}.json")
        with open(raw_data_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        print(f"✓ 原始数据已保存: {raw_data_path}")

        # 提取并保存图片
        if data and 'data' in data:
            result = save_image(data['data'])
            if result:
                print(f"✓ 图片已保存: {result}")

        # 返回成功响应
        return jsonify({
            "code": 200,
            "msg": "success",
            "timestamp": datetime.now().isoformat()
        }), 200

    except Exception as e:
        print(f"✗ 错误: {e}")
        import traceback
        traceback.print_exc()

        return jsonify({
            "code": 500,
            "msg": str(e),
            "timestamp": datetime.now().isoformat()
        }), 500

def save_image(result_data):
    """从回调数据中提取并保存图片"""
    try:
        if not isinstance(result_data, dict):
            return None

        # 查找图片数据
        image_url = result_data.get('imageUrl') or result_data.get('url')
        image_b64 = result_data.get('image') or result_data.get('imageData')

        if not (image_url or image_b64):
            print("⚠️  未找到图片数据")
            return None

        # 生成文件名
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f"persian_dove_{timestamp}.png"
        filepath = os.path.join(OUTPUT_DIR, filename)

        # 保存base64图片
        if image_b64:
            # 处理data URL格式
            if image_b64.startswith('data:image'):
                image_b64 = image_b64.split(',')[1]

            image_data = base64.b64decode(image_b64)

            with open(filepath, 'wb') as f:
                f.write(image_data)

            print(f"✓ Base64图片已保存: {filepath}")
            print(f"✓ 文件大小: {len(image_data)} 字节")
            return filepath

        # 下载URL图片
        elif image_url:
            print(f"正在下载图片: {image_url}")

            response = requests.get(image_url, timeout=30)
            if response.status_code == 200:
                with open(filepath, 'wb') as f:
                    f.write(response.content)

                print(f"✓ URL图片已保存: {filepath}")
                print(f"✓ 文件大小: {len(response.content)} 字节")
                return filepath

        return None

    except Exception as e:
        print(f"✗ 保存图片失败: {e}")
        import traceback
        traceback.print_exc()
        return None

@app.route('/images', methods=['GET'])
def list_images():
    """列出已生成的图片"""
    try:
        images = []
        if os.path.exists(OUTPUT_DIR):
            for filename in os.listdir(OUTPUT_DIR):
                if filename.endswith('.png'):
                    filepath = os.path.join(OUTPUT_DIR, filename)
                    images.append({
                        "filename": filename,
                        "size": os.path.getsize(filepath),
                        "created": datetime.fromtimestamp(
                            os.path.getmtime(filepath)
                        ).isoformat()
                    })

        return jsonify({
            "count": len(images),
            "images": sorted(images, key=lambda x: x['created'], reverse=True)
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/health', methods=['GET'])
def health():
    """健康检查"""
    return jsonify({
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "output_dir": OUTPUT_DIR
    })

if __name__ == '__main__':
    # 本地开发
    print("=" * 60)
    print("🚀 Nano Banana 2 回调服务器")
    print("=" * 60)
    print(f"输出目录: {OUTPUT_DIR}")
    print(f"监听端口: 5000")
    print("=" * 60)

    app.run(host='0.0.0.0', port=5000, debug=False)
