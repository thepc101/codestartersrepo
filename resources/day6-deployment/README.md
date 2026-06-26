# 🚢 Day 6: DevOps, Containerization & Deployment

## 🎯 Learning Objectives
By the end of today, you will:
1.  Understand the core concepts of **DevOps** and why local code needs containerization to run reliably on the cloud.
2.  Write a professional multi-stage **Dockerfile** to package Python or Node.js web applications.
3.  Implement local orchestration using **Docker Compose** to run multiple containers (e.g., application + database) together.
4.  Deploy your finished web applications to the cloud using cloud hosting platforms like **Render**, **Vercel**, and cloud VMs.

---

## 📅 Schedule
1.  **Showcase (50m):** Live package and deploy. We take a raw python script, write a Dockerfile, spin it up on a remote virtual machine, and map a public domain name to it. Shipped live in 10 minutes.
2.  **Guided Workshop (50m):** Deconstructing Docker files. Base images, layers, caching, and copying workspace context. Environment configurations in container runtimes.
3.  **Build Session (70m):** Package one of your daily projects (e.g., the Chatbot or YouTube Summarizer) using Docker, and launch it on a public cloud server.
4.  **Share & Wrap (30m):** Test live URLs, debug VM configurations, and preview Day 7.

---

## 📦 Containerization Reference

### What is Docker?
Docker creates a lightweight, isolated environment (called a **container**) containing your code, runtime libraries, and configurations. This ensures your app runs *identically* on your local computer, a classmate's machine, or a production server.

```text
+------------------------------------------+
|            Your AI Web App              |
| (Python/Node files + secrets loaded)     |
+------------------------------------------+
|      Docker Container Environment        |
| (Linux OS + Python runtime + libraries)   |
+------------------------------------------+
|      Docker Engine (Host OS / VM)       |
+------------------------------------------+
```

### Essential Docker Commands
Open your terminal and run:
*   **Build the Image:** `docker build -t my-ai-app .`
*   **Run the Container:** `docker run -d -p 8080:8080 --env-file .env my-ai-app`
*   **List Running Containers:** `docker ps`
*   **Stop the Container:** `docker stop <container_id>`

---

## 💻 Code Starters

We have provided templates to containerize your applications:

### 🐳 1. The Multi-Stage Dockerfile (`Dockerfile`)
*   👉 File Location: [Dockerfile](Dockerfile)
*   **Purpose:** A template container specification that packages a Python web app using multi-stage builds to minimize image sizes.

### 🔀 2. Multi-Container Orchestration (`docker-compose.yml`)
*   👉 File Location: [docker-compose.yml](docker-compose.yml)
*   **Purpose:** Setup configuration to run your web app and a Redis server (often used by agents for memory storage) side-by-side.
