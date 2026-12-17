# 部署到 GitHub

这个目录可以直接作为仓库根目录。`同频TUNE/` 里的所有内容就是要上传的内容，无需再套一层文件夹。

## 一、仓库基本信息（创建 repo 时填写）

**Repository name**（选一个）：
```
tune-ai       或       tongpin-tune      或       ai-usage-constitution
```

**Description**（直接复制）：
```
别迁就 AI，让 AI 对上你的频率。16型人格的 AI 使用体质处方 —— 一个反向的 MBTI × AI 实验：不教 AI 扮演人格，而是测出你用 AI 的体质，生成可执行处方与 Prompt 改写器。
```

**Topics**（直接复制，逗号分隔）：
```
mbti, prompt-engineering, ai, llm, claude-code, agent-skills, persona, prompt, chinese, productivity
```

**其他设置**：
- Public（开源项目）
- 不要勾选 "Add a README file"（本地已有，避免冲突）
- License 选 MIT（本地已有 LICENSE 文件，也可不勾）

## 二、上传步骤

### 方式 A：GitHub 网页直接拖拽（最简单）

1. 打开 https://github.com/new ，按上面填写信息创建空仓库。
2. 进入新仓库页面，点 **"uploading an existing file"**。
3. 把 `同频TUNE/` 目录里的**全部文件和文件夹**拖进去（包括隐藏的 `.gitignore`）。
4. 底部填 commit message：`Initial commit: 同频 TUNE v1.0`，点 Commit。

> 注意：拖整个文件夹时，确保仓库根目录直接是 `index.html`、`README.md`，而不是 `同频TUNE/index.html`。

### 方式 B：命令行（推荐，能正确保留隐藏文件）

在 `同频TUNE/` 目录里打开终端，依次执行：

```bash
cd "同频TUNE 的实际路径"

git init
git add .
git commit -m "Initial commit: 同频 TUNE v1.0"

# 换成你自己的用户名和仓库名
git remote add origin https://github.com/你的用户名/tune-ai.git
git branch -M main
git push -u origin main
```

`.gitignore` 会自动排除 `.miora` 内部文件，不用手动删。

## 三、开启网页在线预览（可选，推荐）

README 里的 `index.html` 只有在仓库里直接打开才能看源码。想让别人**在线直接体验**，开 GitHub Pages：

1. 仓库页面 → **Settings** → 左侧 **Pages**。
2. Build and deployment → Source 选 **Deploy from a branch**。
3. Branch 选 `main`，目录选 `/ (root)` → Save。
4. 等几十秒，访问地址形如：
   ```
   https://你的用户名.github.io/tune-ai/
   ```
5. 把这个链接加到 README 顶部，别人点开就能玩。

> 视频文件（619KB）和截图（约 500KB）都会正常显示，GitHub 对这种体积没有压力。

## 四、上传后自检清单

- [ ] 仓库首页能看到 README 的反转对比图和截图（不是裂图）
- [ ] `index.html` 能在线打开，选类型/拖滑块/生成处方都正常
- [ ] `skill-package/` 目录完整（SKILL.md + references 4 个文件）
- [ ] LICENSE 显示为 MIT
- [ ] 没有 `.miora` 等内部文件被上传
- [ ] 视频能在仓库里直接播放

## 五、发一个 Release（可选）

想让项目更像正式产品，可以打一个 tag：

```bash
git tag -a v1.0.0 -m "同频 TUNE 首版发布"
git push origin v1.0.0
```

然后在 GitHub 仓库 → Releases → Draft a new release，选 `v1.0.0`，写点发布说明即可。
