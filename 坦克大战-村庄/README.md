# 坦克大战——村庄

用 Pygame 写的 2D 射击小游戏：守住村庄，用炮弹击退一波波来袭的敌方坦克。

这是我 Python 课的射击游戏作业，做成可以直接上传 GitHub 的完整项目结构。

## 运行方法

```bash
# 1. 安装依赖
pip install -r requirements.txt

# 2. 运行（在项目目录里执行）
python main.py
```

> 项目里所有图片、音乐都用 `os.path.join(项目目录, "assets", ...)` 读取，
> 不依赖某台电脑的固定盘符，所以换电脑、克隆到别的机器上都能直接跑。

## 操作说明

| 按键 | 作用 |
| --- | --- |
| ↑ / ↓ | 玩家坦克上下移动 |
| 空格 | 发射炮弹（带射击音效） |
| ESC | 退出游戏 |

- 开局有一段字幕："村庄正在被攻击！！！请抵御敌人保卫村庄"，2 秒后自动进入游戏，按任意键可跳过。
- 打中一辆敌方坦克会触发爆炸粒子特效，并立刻补一辆新坦克，屏幕上始终有 9 辆敌人。
- 左上角显示 Score。

## 目录结构

```
坦克大战-村庄/
├── main.py                 # 游戏主程序
├── requirements.txt        # 依赖清单
├── .gitignore
├── README.md
└── assets/
    ├── images/
    │   ├── background.png  # 背景图（村庄）
    │   ├── player_tank.png # 玩家坦克（100×100）
    │   ├── enemy_tank.png  # 敌方坦克（100×100）
    │   └── bullet.jpg      # 炮弹图（30×30）
    └── audio/
        ├── bgm.ogg         # 背景音乐（循环播放）
        ├── shoot.mp3       # 射击音效
        └── bgm_free.mp3    # 备用背景音乐，暂时没有用到
```

## 上传到 GitHub 的步骤

```bash
git init
git add .
git commit -m "坦克大战小游戏"
git branch -M main
git remote add origin https://github.com/你的用户名/仓库名.git
git push -u origin main
```

如果仓库开了 Git LFS 就不需要处理音频体积；`bgm_free.mp3` 有 3.8 MB，
嫌仓库太大的话可以把它删掉，代码里并没有用到它。

## 说明

- 字体：字幕优先用 Windows 的「黑体 / 微软雅黑」，找不到时自动退回到系统字体，
  因此在 macOS / Linux 上也能运行（Linux 需装中文字体，否则字幕会显示成方块）。
- 图片尺寸在打包时已经统一缩好（100×100 / 30×30），所以代码里不再需要用 PIL 运行时缩放，
  依赖里也就只有 pygame。
