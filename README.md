# Project to Interview · 从项目源码到面试计划

把一个代码仓库变成一份**按岗位定制的技术面试学习计划**。告诉 Codex 你会什么、想投什么岗、每天有多少时间，就能得到一份带源码入口、动手练习和验收标准的日程表。

**[English](README.en.md)** · [查看完整的 7 天示例](examples/plan.zh-CN.md) · [阅读 Skill 指令](SKILL.md) · [MIT 许可证](LICENSE)

> 明天开始看一个项目，多久能讲透？面试官追问时，哪几行代码值得回去看？如果只剩一周，该先练什么？

## 先看效果

输入一条请求即可。

```text
$project-to-interview-skill 分析 examples/lru_cache.py。
我会 Python 字典，准备后端开发面试，每天 2 小时，只有 7 天。
我想知道多久能讲透这个项目，多久能从零写出来。
```

以下摘自[示例计划](examples/plan.zh-CN.md)。这个小项目预计用 **5～7 个学习日**准备项目追问，用 **8～12 个学习日**独立重写并验证。两项都是从今天开始算的累计时间。

| 哪一天 | 从哪里读 | 练到什么程度 |
|---|---|---|
| Day 1 | `LRUCache.get` 和 `put` | 手推容量为 2 时，写 A、写 B、读 A、写 C 后淘汰哪个键 |
| Day 3 | `test_read_refreshes_recency` | 在副本里删掉读取时的刷新操作，先预测失败断言，再运行测试 |
| Day 6 | 只看接口与测试 | 从空文件重写，记录第一个失败用例及修复过程 |

**面试追问**　如果读取不会更新顺序，LRU 会在哪一组请求下淘汰错误的键？

## 快速开始

**直接体验**　克隆仓库，用 Codex 打开该目录，发送下面的请求。这个方式无需安装 Skill。

```sh
git clone https://github.com/songshihua/project-to-interview-skill.git
```

```text
请按 ./SKILL.md 的方法分析 ./examples/lru_cache.py，
为后端开发岗制定 7 天计划，每天 2 小时。
```

**安装后分析自己的项目**　将本仓库克隆到个人 Skills 目录。下列命令使用默认位置。如果自定义了 `CODEX_HOME`，请把目标目录换成它下面的 `skills/project-to-interview-skill`。已克隆的用户也可以直接复制仓库文件夹到该位置。

Windows PowerShell

```powershell
git clone https://github.com/songshihua/project-to-interview-skill.git "$HOME\.codex\skills\project-to-interview-skill"
```

macOS / Linux

```sh
git clone https://github.com/songshihua/project-to-interview-skill.git "$HOME/.codex/skills/project-to-interview-skill"
```

在目标项目中开启新的 Codex 会话，输入 `$project-to-interview-skill` 和你的目标。如果未被识别，检查安装目录下是否直接包含 `SKILL.md`，然后重启 Codex。Skill 本身不依赖 Python、GPU 或第三方库。可选的缓存示例使用 Python 3 标准库，在本仓库根目录运行 `python examples/lru_cache.py -v` 即可验证。

## 可以直接复制的提问

**模型部署与推理优化**

```text
$project-to-interview-skill 分析当前仓库，目标是模型部署和推理优化岗。
我已掌握 Transformer，每天 4～6 小时，准备 45 天。
请把代码已经实现的功能、已有测试结果、还需要补做的实验分开写。
```

**嵌入式开发与端侧部署**

```text
$project-to-interview-skill 只看音频采集和推理模块。
我会 C++，没用过开发板。工作日每天 1 小时，周末每天 3 小时，
从周一开始学两周。哪些任务可以先在电脑上做，哪些必须上板验证？
```

**面试前冲刺**

```text
$project-to-interview-skill 我准备 Java 后端面试，只剩 3 天，每天 90 分钟。
请从当前项目挑一条最值得讲的请求链路。每天安排一个故障场景，
给出追问、验证办法和可以暂时跳过的内容。
```

## 每份完整计划包含什么

| 部分 | 会得到什么 |
|---|---|
| 一、学习周期 | 分别估算理解、复现、面试、独立开发所需的累计小时和学习日 |
| 二、分阶段学习 | 每天读哪段源码、做什么练习、如何验收、可能被怎样追问 |
| 三、每日分配 | 结合你的时间安排原理、读代码、动手实验、复盘与口述 |
| 四、面试重点 | 按岗位排列技术点，给出优先级、代码依据和典型问题 |
| 五、建议与目标 | 今天的第一步、截止日前的取舍、独立开发还缺什么 |

时间是基于现有材料和个人基础的估计。建议做完第一个阶段后，用实际耗时重新校准。只有 README 或项目描述时也可以使用，计划会标注待验证项。分析默认只读，生成计划无需执行目标项目的安装脚本。

## 反馈与贡献

欢迎在 [Issues](https://github.com/songshihua/project-to-interview-skill/issues) 分享一条脱敏的输入、目标岗位、实际可用时间，以及哪一项计划不符合预期。提交改动前请按[验收用例](tests/scenarios.md)检查结果，避免在公开记录中粘贴私有源码、密钥或内部地址。
