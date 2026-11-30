# macOS 原生组件构建与权限说明

本目录仅保留源码与构建脚本，不直接提交未签名二进制文件。

## 1. 构建组件

- **ScreenCaptureKit 音频捕获**：
  ```bash
  bash tools/macos/build_sck_audio.sh
  ```
- **Karabiner VirtualHID 客户端**：
  ```bash
  bash tools/macos/build_vhid_click_client.sh
  ```

## 2. 签名与权限模型

- CI 或本地打包时应对生成的 `.dylib` 与可执行文件进行签名（`codesign`）。
- 建议将 `vhid_click_client` 安装到 root 拥有的固定路径（如 `/usr/local/libexec/onedragon/vhid_click_client`）或注册为 `launchd` 服务，通过本地 IPC 与主程序通信，避免直接以 `sudo -n` 执行仓库内用户可写路径下的二进制。
