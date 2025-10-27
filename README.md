# 数据可视化互动平台

📊 一个基于Python和JavaScript的交互式数据可视化网页应用，支持多种图表类型和实时交互功能。

## 🌟 项目特色

- **双语言支持**：Python后端API + JavaScript前端可视化
- **多种图表类型**：折线图、柱状图、饼图、散点图等
- **实时交互**：滑块控制、数据排序、动态更新
- **响应式设计**：适配桌面和移动设备
- **离线可用**：纯前端版本无需网络连接

## 🚀 快速开始

### 方式一：直接使用前端版本（推荐）

1. 下载项目文件
2. 打开 `index_local.html` 文件
```bash
# 直接在浏览器中打开
# 或使用Python简单服务器
python -m http.server 8000
# 然后访问 http://localhost:8000
```

### 方式二：使用完整版本（包含Python后端）

1. 安装依赖
```bash
pip install -r requirements.txt
```

2. 启动服务器
```bash
python app.py
```

3. 访问应用
打开浏览器访问 `http://localhost:5000`

## 📁 项目结构

```
data-visualization-platform/
├── index.html              # 主页面（Flask模板）
├── index_local.html        # 纯前端版本（推荐）
├── app.py                  # Python Flask后端服务器
├── script.js               # 前端交互逻辑
├── styles.css              # 样式文件
├── requirements.txt        # Python依赖包
├── README.md               # 项目说明文档
└── templates/              # Flask模板目录
    └── index.html          # 主页面模板
```

## 📊 功能模块

### 1. Python可视化模块
- **正弦余弦曲线**：可调整频率和振幅的数学函数可视化
- **电影票房排行榜**：2019年内地电影票房数据，支持排序功能

### 2. JavaScript可视化模块
- **支付宝月账单报告**：饼图展示消费分布，支持角度调整
- **汽车速度与制动距离**：散点图展示物理关系，带趋势线

### 3. 互动功能模块
- **自定义数据输入**：支持用户输入数据生成图表
- **动态图表生成**：多种图表类型切换（折线图、柱状图、饼图、散点图）
- **实时参数调整**：滑块控制图表参数

## 🛠 技术栈

### 前端技术
- **HTML5** + **CSS3**：页面结构和样式
- **JavaScript**：交互逻辑和数据处理
- **Canvas API**：图形绘制和动画
- **响应式设计**：移动端适配

### 后端技术（可选）
- **Python Flask**：Web服务器框架
- **NumPy**：科学计算和数据处理
- **Matplotlib**：数据可视化（API接口）

## 📄 许可证

本项目采用 MIT 许可证

## 🙏 致谢

- 数据来源：公开数据集
- 图标设计：使用Emoji表情符号
- 灵感来源：Matplotlib可视化案例