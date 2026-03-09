# Nano Banana 2 Callback Server

KIE.AI Nano Banana 2 图片生成回调接收服务器。

## 部署方式

在Railway部署：
1. 访问 https://railway.app/new
2. 选择此仓库
3. 点击 Deploy Now

## 回调地址

部署后，你的回调地址为：
`https://your-project.up.railway.app/api/callback`

## 端点

- `GET /` - 健康检查
- `POST /api/callback` - 接收Nano Banana 2回调
- `GET /images` - 查看已生成的图片
- `GET /health` - 健康状态
