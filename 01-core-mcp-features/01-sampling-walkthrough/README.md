# Sampling Walkthrough

## 快速开始

### 初始化依赖

```bash
uv sync
```

### 运行客户端
```bash
uv run src/client.py
```

样例输出如下
```bash
[09/02/25 01:55:09] INFO     Processing request of type CallToolRequest                                                                                                                                                                   server.py:624
[09/02/25 01:55:14] INFO     Processing request of type ListToolsRequest                                                                                                                                                                  server.py:624
[TextContent(type='text', text='The text states that on the client side, you need to implement a sampling callback that will process a list of messages received from the server.  \n\n**Summary:**  \n*Client-side implementation requires a sampling callback to handle server-provided messages.*', annotations=None, meta=None)]
```
