# 项目结构（PRD v2.0 骨架）

```text
baoying-ai-agent/
├── .env.example
├── cursor-rules.md
├── docker-compose.yml
├── requirements.txt
├── README.md
├── PROJECT_STRUCTURE.md
├── backend/
│   ├── Dockerfile
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py
│   │   ├── api/v1/
│   │   │   ├── router.py
│   │   │   └── endpoints/
│   │   │       ├── chat.py
│   │   │       ├── orders.py
│   │   │       ├── handoff.py
│   │   │       └── dealer.py
│   │   ├── core/
│   │   │   └── config.py
│   │   ├── schemas/
│   │   │   └── chat.py
│   │   ├── prompts/
│   │   │   └── system.py
│   │   ├── services/
│   │   │   ├── agent/
│   │   │   │   ├── state.py
│   │   │   │   ├── nodes.py
│   │   │   │   └── graph.py
│   │   │   ├── compliance/
│   │   │   │   └── guardrails.py
│   │   │   ├── llm/
│   │   │   │   └── client.py
│   │   │   ├── rag/
│   │   │   │   ├── retriever.py
│   │   │   │   └── index_builder.py
│   │   │   ├── multimodal/
│   │   │   │   ├── asr_tts.py
│   │   │   │   └── vision.py
│   │   │   ├── integration/
│   │   │   │   ├── order_api.py
│   │   │   │   └── analytics.py
│   │   │   └── session/
│   │   │       └── cache.py
│   │   ├── db/
│   │   │   ├── base.py
│   │   │   ├── session.py
│   │   │   └── models.py
│   │   └── utils/
│   │       └── streaming.py
│   └── tests/
│       ├── test_health.py
│       └── test_compliance.py
├── frontend-web/
│   ├── package.json
│   ├── index.html
│   ├── vite.config.ts
│   └── src/
│       ├── main.tsx
│       ├── api/chat.ts
│       ├── pages/App.tsx
│       └── styles/global.css
├── frontend-taro/
│   ├── package.json
│   └── src/
│       ├── app.tsx
│       ├── app.config.ts
│       ├── pages/chat/
│       │   ├── index.tsx
│       │   └── index.config.ts
│       └── services/api.ts
├── scripts/
│   ├── build_kb.py
│   └── seed_demo_data.py
├── deploy/
│   └── nginx/
└── knowledge_base/
    ├── raw/
    │   └── .gitkeep
    ├── processed/
    │   └── .gitkeep
    └── embeddings/
        └── .gitkeep
```
