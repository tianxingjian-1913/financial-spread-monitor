# 📱 将仪表盘变成安卓 APP

## ✅ 已完成的配置

项目已配置为 **PWA（渐进式Web应用）**，支持：

- 📱 添加到手机主屏幕
- 🔄 离线访问
- ⚡ 快速加载
- 🔔 自动更新

---

## 🚀 方法一：GitHub Pages 部署（推荐）

### 第一步：上传到 GitHub

```bash
cd C:\Users\86133\.qclaw\workspace\financial-spread-monitor

git init
git add .
git commit -m "PWA: A股股债利差监控APP"
git branch -M main
git remote add origin https://github.com/你的用户名/financial-spread-monitor.git
git push -u origin main
```

### 第二步：启用 GitHub Pages

1. GitHub 仓库 → Settings → Pages
2. Source 选择 **GitHub Actions**
3. 保存

### 第三步：在安卓手机安装

1. 打开 Chrome 浏览器
2. 访问 `https://你的用户名.github.io/financial-spread-monitor/`
3. 等待页面加载完成
4. 点击右上角 **⋮** 菜单
5. 选择 **"添加到主屏幕"** 或 **"安装应用"**
6. 确认安装

✅ **完成！** APP 图标会出现在手机桌面，点击即可使用。

---

## 🎨 方法二：生成正式 APP 图标

### 使用在线工具生成图标

1. 访问 **https://realfavicongenerator.net/**
2. 上传 `icons/icon.svg` 文件
3. 选择 Android 平台
4. 点击生成并下载
5. 解压到 `icons/` 目录

### 或使用 PWA Builder

1. 访问 **https://www.pwabuilder.com/**
2. 输入你的 GitHub Pages 网址
3. 点击 "Generate"
4. 下载 Android APK（可选）

---

## 📦 方法三：打包成 APK（高级）

如果需要上架 Google Play 或分发 APK：

### 使用 Bubblewrap（Google 官方工具）

```bash
# 安装 Node.js 后执行
npm install -g @anthropic/bubblewrap

# 初始化 TWA 项目
bubblewrap init --manifest https://你的用户名.github.io/financial-spread-monitor/manifest.json

# 构建 APK
bubblewrap build
```

### 使用 PWA Builder

1. 访问 https://www.pwabuilder.com/
2. 输入网址
3. 选择 Android
4. 下载 APK 或 AAB（上架用）

---

## 🔧 当前项目结构

```
financial-spread-monitor/
├── index.html          # 主页面（已配置PWA）
├── manifest.json       # PWA 配置文件
├── sw.js              # Service Worker（离线支持）
├── data.json          # 市场数据
├── icons/
│   └── icon.svg       # APP 图标
└── .github/
    └── workflows/
        └── update-data.yml  # 自动更新
```

---

## 📱 安装后的体验

- ✅ 全屏运行，像原生 APP
- ✅ 有独立的启动图标
- ✅ 支持离线查看上次数据
- ✅ 自动检查更新
- ✅ 推送通知（需额外配置）

---

## 🌐 多平台支持

| 平台 | 安装方式 |
|------|----------|
| 📱 Android | Chrome 菜单 → 添加到主屏幕 |
| 🍎 iOS | Safari 分享 → 添加到主屏幕 |
| 💻 Windows | Edge 菜单 → 安装此站点为应用 |
| 🐧 Linux | Chrome 菜单 → 安装应用 |

---

## ⚠️ 注意事项

1. **必须使用 HTTPS**：GitHub Pages 默认支持
2. **首次加载需要网络**：之后可离线
3. **图标建议使用 PNG**：兼容性更好

---

## 🎉 快速开始

最简单的方式：

1. 部署到 GitHub Pages
2. 手机 Chrome 打开网址
3. 菜单 → 添加到主屏幕
4. 完成！

无需任何打包工具，5分钟搞定。