# State and the StreamableHTTP transport

## 1. 快速开始

### 1.1. 拉取依赖

```bash
uv sync
```

### 1.2. 运行 MCP 服务器

```bash
uv run main.py
```

### 1.3. 服务端与 MCP 服务器交互
浏览器打开页面 `127.0.0.1:8000`，依次发送 `Initialize` 请求、`Initialized` 通知、调用 `add` 工具即可。


## 2. 温馨提示
- 浏览器客户端往 MCP 服务器发送请求时，如果 IP 和服务端监听的 IP 不一致，要服务端配置支持 CORS 跨域访问。
  - 具体配置参见 [MCP 官方 python-sdk 为浏览器客户端配置 CORS][python-sdk-cors-config]。个人没有配置成功 =_=

[python-sdk-cors-config]: https://github.com/modelcontextprotocol/python-sdk/tree/47d35f0b3ca2e59ddc26ddc0f2a816ac3dc8df9b?tab=readme-ov-file#cors-configuration-for-browser-based-clients
