# Minecraft Gboard 字典

这是一个为 Google Gboard 输入法设计的 Minecraft 词汇字典项目。该字典将 Minecraft 中的英文快捷方式映射到对应的中文名称，帮助用户在输入法中快速输入 Minecraft 相关词汇。

## 项目结构

- `dictionary.txt`：最终生成的 Gboard 字典文件，包含快捷方式和中文词汇的映射。
- `origin.txt`：原始的 Minecraft 物品和方块名称列表（中文）。
- `origin_filtered.txt`：经过筛选的 Minecraft 名称列表。
- `main.py`：一个简单的 GUI 工具，用于手动筛选 `origin.txt` 中的词汇。

## 使用方法

### 1. 安装字典到 Gboard

1. 将 `dictionary.txt` 文件复制到您的设备上。
2. 在 Gboard 设置中，找到“字典”或“个人字典”选项。
3. 导入 `dictionary.txt` 文件。
4. 重启 Gboard 或重新启动设备以应用更改。

### 2. 生成或筛选字典

如果您想添加新的 Minecraft 词汇或重新筛选现有词汇：

1. 运行 `main.py`：
   ```
   python main.py
   ```
2. 在 GUI 中点击“打开文件”按钮，选择 `origin.txt`。
3. 程序会逐行显示词汇：
   - 按 `Y` 或 `y` 保留该行。
   - 按 `N` 或 `n` 跳过该行。
   - 按 `Q` 或 `q` 退出程序。
4. 筛选完成后，会生成 `origin_filtered.txt` 文件。

### 3. 转换为 Gboard 格式

目前，`dictionary.txt` 是手动创建的 Gboard 格式文件。如果需要自动化转换，您可以根据 `origin_filtered.txt` 生成相应的快捷方式映射。

## 字典格式

`dictionary.txt` 遵循 Gboard 字典格式：

```
# Gboard Dictionary version:2
# Gboard Dictionary format:shortcut	word	language_tag	pos_tag
shortcut	word	zh-CN	
# From OS
```

- `shortcut`：快捷输入的英文字符串。
- `word`：对应的中文词汇。
- `language_tag`：语言标签（此处为 `zh-CN`）。
- `pos_tag`：词性标签（可选）。
- ⚠️ 注意：“From OS”必须保留，否则导入时会出问题。

## 贡献

欢迎在 Issues 中贡献新的 Minecraft 词汇！

## 许可证

本项目采用 MIT 许可证。

## 注意事项

- 该字典基于 Minecraft 的中文翻译，可能不包含所有物品或最新版本的内容。
- 请确保您的 Gboard 版本支持自定义字典导入。
- 如果遇到问题，请检查字典文件的编码（应为 UTF-8）。