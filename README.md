# 葆婴AI智能健康助手（Baoying AI Health Agent）

企业级 AI 健康助手项目骨架（PRD v2.0），支持：
- FastAPI + LangGraph + LangChain + LlamaIndex + Milvus
- React 18 + Vite 网页端
- Taro 3 小程序/H5 端
- SQLite/PostgreSQL + Redis
- Docker Compose 本地一键拉起
- 合规输出与多渠道接入预留

## 1. 快速启动

### 1.1 环境准备
```bash
cp .env.example .env
python3.11 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 1.2 启动基础依赖（Redis + Milvus）
```bash
docker compose up -d redis etcd minio milvus
```

### 1.3 构建知识库向量索引
```bash
export PYTHONPATH=backend
python scripts/build_kb.py
```

### 1.4 启动后端
```bash
export PYTHONPATH=backend
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### 1.5 启动 Web 前端
```bash
cd frontend-web
npm install
npm run dev
```

### 1.6 启动 Taro 小程序端
```bash
cd frontend-taro
npm install
npm run dev:weapp
```

## 2. 关键接口
- `GET /health`：健康检查
- `POST /api/v1/chat`：AI 对话（LangGraph 主链路）
- `POST /api/v1/chat/stream`：SSE 流式输出
- `POST /api/v1/orders/query`：订单查询（预留）
- `POST /api/v1/orders/subscription`：订阅修改（预留）
- `POST /api/v1/handoff/human`：人工转接
- `POST /api/v1/dealer/weekly-digest`：经销商周报

工具调用预留（在 Agent 节点中可拓展）：
- 订单查询/订阅修改
- 人工转接
- 图像识别（产品包装）
- 语音 ASR/TTS

## 3. 合规策略（已内置）
- 强制身份声明：`我是葆婴AI健康助手，由大模型驱动。`
- 禁止诊断/治疗/处方/替代药物建议
- 强制结尾：
  `温馨提示：保健食品不能代替药物，请咨询医师`

实现位置：
- `backend/app/services/compliance/guardrails.py`
- `cursor-rules.md`

## 4. 知识库内容范围（PRD）
- 保健食品、普通食品
- CELAVIVE 护肤
- 妈妈加油组合
- 体重管理（轻赢99、智能体脂秤）
- 精准营养（PQQ + InCelligence 细胞科技）
- 定期自动订货、周结周发

## 5. Docker 一体化启动
```bash
cp .env.example .env
docker compose up -d --build
```

后端地址：`http://localhost:8000`

## 6. 测试
```bash
export PYTHONPATH=backend
pytest backend/tests -q
```

## 7. Cursor 后续迭代指令（建议）
可直接在 Cursor 中给 Agent 下达以下迭代任务：

1) **升级真实 LLM Provider 路由**
```text
将 backend/app/services/llm/client.py 改造为 provider router，支持 qwen、doubao、ollama 三选一，带流式输出与重试。
```

2) **补全 RAG 混合检索**
```text
为 retriever.py 增加关键词 + 向量混合检索与 rerank，返回来源文档 metadata（标题、链接、更新时间）。
```

3) **接入订单系统**
```text
把 order_api.py 从 mock 改为真实 HTTP client，新增签名鉴权、中台超时重试、幂等日志。
```

4) **完善多模态**
```text
实现语音输入输出（ASR+TTS）真实调用，并在 chat 接口新增语音响应格式。
```

5) **上生产部署**
```text
补充 k8s/serverless 部署清单、灰度发布、监控告警（QPS/错误率/token 成本）和审计日志。
```
