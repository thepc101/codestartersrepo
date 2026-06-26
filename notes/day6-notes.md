# 📓 Lecture Notes: Day 6 - Virtualization, Docker & Deployment

## 1. The Deployment Problem
A common issue in software development is:
> *"It works on my machine, but it fails on the server!"*

This happens because of configuration differences between environments:
*   Different operating systems (Mac local vs. Linux cloud).
*   Missing dependencies or conflicting version libraries.
*   Misconfigured environment variable paths.

---

## 2. Virtualization vs. Containerization

To solve the deployment problem, developers isolate applications.

### 💻 Virtual Machines (VMs)
*   Virtualizes the **hardware layer**.
*   Each VM runs a full guest operating system, which requires massive memory, CPU overhead, and takes minutes to boot.

### 🐳 Containers (Docker)
*   Virtualizes the **operating system layer**.
*   Containers share the host operating system's kernel, making them extremely lightweight, small (usually under 500MB), and bootable in seconds.

```text
+-----------------------+     +-----------------------+
|  App A   |   App B    |     |  App A   |   App B    |
+-----------------------+     +-----------------------+
|  Libs    |   Libs     |     |  Libs    |   Libs     |
+-----------------------+     +-----------------------+
|   Guest OS (Linux)    |     |    Docker Engine      |
+-----------------------+     +-----------------------+
|      Hypervisor       |     |       Host OS         |
+-----------------------+     +-----------------------+
|    Host Hardware      |     |    Host Hardware      |
+-----------------------+     +-----------------------+
    Virtual Machines               Containers
```

---

## 3. Anatomy of a Dockerfile

A Dockerfile contains instructions to build a container image step-by-step:

1.  **`FROM`:** Set the base environment (e.g. `python:3.11-slim`).
2.  **`WORKDIR`:** Define the working directory inside the container.
3.  **`COPY`:** Move files from your local computer into the container.
4.  **`RUN`:** Execute build commands (e.g. `pip install -r requirements.txt`).
5.  **`ENV`:** Set runtime environment variables.
6.  **`EXPOSE`:** Declare which network port the container listens on.
7.  **`CMD`:** The command that runs automatically when the container starts (e.g., launching your web server).

---

## 4. Multi-Stage Builds (Production Optimization)
To keep production images small and secure:
*   Use a **Builder Stage** containing compiler dependencies to install libraries.
*   Copy only the compiled dependencies into a clean, minimal **Runner Stage**.
*   This removes unnecessary compilation bloat (compilers, build headers), keeping the final image small and fast to deploy.
