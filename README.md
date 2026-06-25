# JobMatch AI

智能岗位抓取与简历匹配系统 MVP。  
An MVP for intelligent job crawling, resume parsing, and AI-powered job matching.

## 中文说明

### 项目简介

JobMatch AI 用于自动采集岗位信息、解析求职者简历，并通过语义相似度计算推荐最匹配的职位。项目当前实现了后端 MVP，适合作为面试展示、毕业项目或后续扩展为完整求职自动化系统。

### 当前功能

- FastAPI 后端服务
- PostgreSQL/SQLite 数据模型：用户、职位、匹配结果
- 简历上传与解析：支持 `txt`、`pdf`、`docx`
- 技能提取：从简历文本中识别常见技术栈
- AI 匹配服务：优先使用 `sentence-transformers`，未安装时自动降级为词向量余弦相似度
- 推荐接口：返回 Top N 职位和匹配分数
- Celery + Redis 任务骨架
- Scrapy/Playwright 爬虫扩展入口
- Docker Compose 部署配置

### 本地运行

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

访问：

- API 文档：http://127.0.0.1:8000/docs
- 健康检查：http://127.0.0.1:8000/health

默认未配置 `DATABASE_URL` 时会使用本地 SQLite：`jobmatch.db`。

### Docker 运行

```bash
docker compose up --build
```

服务：

- API：http://127.0.0.1:8000
- PostgreSQL：`localhost:5432`
- Redis：`localhost:6379`
- Celery worker：`jobmatch-worker`

### API 示例

获取职位：

```http
GET /api/jobs
```

创建职位：

```http
POST /api/jobs
Content-Type: application/json

{
  "title": "Python Developer",
  "company": "Google",
  "location": "Dublin",
  "salary": "EUR 50k-70k",
  "skills": "Python, SQL, Docker",
  "description": "Build backend APIs with Python and FastAPI.",
  "url": "https://careers.google.com/"
}
```

上传简历：

```http
POST /api/resume/upload
Content-Type: multipart/form-data

file=<resume.txt|resume.pdf|resume.docx>
name=Demo User
email=demo@example.com
```

开始匹配：

```http
POST /api/match
Content-Type: application/json

{
  "user_id": 1,
  "top_n": 5
}
```

### 项目结构

```text
app/
  api/          FastAPI 路由
  core/         配置
  database/     SQLAlchemy 会话
  models/       数据库模型
  schemas/      Pydantic DTO
  services/     简历解析、Embedding、推荐逻辑
  tasks/        Celery 任务
crawler/        Scrapy/Playwright 扩展入口
```

### 后续路线

1. 接入真实 Scrapy/Playwright 站点爬虫。
2. 增加 Alembic 数据库迁移。
3. 将职位 embedding 缓存到 FAISS，避免每次匹配重复编码。
4. 增加前端页面：简历上传、职位列表、推荐结果。
5. 扩展自动投递模块，优先从 Easy Apply 类流程开始。

## English

### Overview

JobMatch AI is an intelligent job crawling and resume matching system. It collects job postings, parses candidate resumes, extracts skills, and ranks jobs by semantic relevance. This repository currently provides a backend MVP that can be used for interviews, portfolio demos, or as a foundation for a full job automation platform.

### Features

- FastAPI backend service
- PostgreSQL/SQLite data models for users, jobs, and match results
- Resume upload and parsing for `txt`, `pdf`, and `docx`
- Skill extraction from resume text
- AI matching service using `sentence-transformers` when available, with a token cosine fallback
- Top N job recommendation API
- Celery + Redis task scaffold
- Scrapy/Playwright crawler extension points
- Docker Compose deployment setup

### Local Setup

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open:

- API docs: http://127.0.0.1:8000/docs
- Health check: http://127.0.0.1:8000/health

If `DATABASE_URL` is not configured, the app uses local SQLite at `jobmatch.db`.

### Docker Setup

```bash
docker compose up --build
```

Services:

- API: http://127.0.0.1:8000
- PostgreSQL: `localhost:5432`
- Redis: `localhost:6379`
- Celery worker: `jobmatch-worker`

### API Examples

List jobs:

```http
GET /api/jobs
```

Create a job:

```http
POST /api/jobs
Content-Type: application/json

{
  "title": "Python Developer",
  "company": "Google",
  "location": "Dublin",
  "salary": "EUR 50k-70k",
  "skills": "Python, SQL, Docker",
  "description": "Build backend APIs with Python and FastAPI.",
  "url": "https://careers.google.com/"
}
```

Upload a resume:

```http
POST /api/resume/upload
Content-Type: multipart/form-data

file=<resume.txt|resume.pdf|resume.docx>
name=Demo User
email=demo@example.com
```

Run matching:

```http
POST /api/match
Content-Type: application/json

{
  "user_id": 1,
  "top_n": 5
}
```

### Project Structure

```text
app/
  api/          FastAPI routers
  core/         Configuration
  database/     SQLAlchemy session
  models/       Database models
  schemas/      Pydantic DTOs
  services/     Resume parsing, embeddings, recommendation logic
  tasks/        Celery tasks
crawler/        Scrapy/Playwright extension points
```

### Roadmap

1. Add real Scrapy/Playwright crawlers for job boards.
2. Add Alembic database migrations.
3. Cache job embeddings in FAISS to avoid repeated encoding.
4. Build a frontend for resume upload, job browsing, and recommendation results.
5. Extend automatic application workflows, starting with Easy Apply style flows.
