from flask import Flask, jsonify, request, render_template
from flask_cors import CORS
import numpy as np
import json
import os

app = Flask(__name__)
CORS(app)  # 允许跨域请求

# 首页路由
@app.route('/')
def index():
    return render_template('index.html')

# API路由 - 获取正弦余弦数据
@app.route('/api/sincos')
def get_sin_cos_data():
    frequency = float(request.args.get('frequency', 1))
    amplitude = float(request.args.get('amplitude', 1))
    
    x = np.linspace(-np.pi, np.pi, 256)
    sin_data = amplitude * np.sin(frequency * x)
    cos_data = amplitude * np.cos(frequency * x)
    
    return jsonify({
        'x': x.tolist(),
        'sin': sin_data.tolist(),
        'cos': cos_data.tolist()
    })

# API路由 - 获取电影票房数据
@app.route('/api/movies')
def get_movie_data():
    movie_data = {
        'labels': ["哪吒之魔童降世", "流浪地球", "复仇者联盟4:终局之战", 
                  "疯狂的外星人", "飞驰人生", "烈火英雄", "蜘蛛侠:英雄远征", 
                  "速度与激情:特别行动", "扫毒2天地对决", "大黄蜂","惊奇队长", 
                  "比悲伤更悲伤的故事", "哥斯拉2:怪兽之王", "阿丽塔:战斗天使", 
                  "银河补习班"],
        'values': [48.57, 46.18, 42.05, 21.83, 17.03, 16.70, 14.01, 13.84, 
                  12.85, 11.38, 10.25, 9.46, 9.27, 8.88, 8.64]
    }
    return jsonify(movie_data)

# API路由 - 获取支付宝账单数据
@app.route('/api/alipay')
def get_alipay_data():
    alipay_data = {
        'categories': ['购物', '人情往来', '餐饮美食', '通信物流', '生活日用', '交通出行', '休闲娱乐', '其他'],
        'values': [800, 100, 1000, 200, 300, 200, 200, 200]
    }
    return jsonify(alipay_data)

# API路由 - 获取速度距离数据
@app.route('/api/speed')
def get_speed_data():
    speed_data = {
        'speed': [10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 120, 130, 140, 150, 160, 170, 180, 190, 200],
        'distance': [0.5, 2.0, 4.4, 7.9, 12.3, 17.7, 24.1, 31.5, 39.9, 49.2, 59.5, 70.8, 83.1, 96.4, 110.7, 126.0, 142.2, 159.4, 177.6, 196.8]
    }
    return jsonify(speed_data)

# API路由 - 处理自定义数据
@app.route('/api/custom', methods=['POST'])
def process_custom_data():
    data = request.get_json()
    
    if not data or 'values' not in data:
        return jsonify({'error': '无效的数据格式'}), 400
    
    values = data['values']
    
    # 基本统计分析
    stats = {
        'count': len(values),
        'sum': sum(values),
        'mean': np.mean(values) if values else 0,
        'median': np.median(values) if values else 0,
        'std': np.std(values) if len(values) > 1 else 0,
        'min': min(values) if values else 0,
        'max': max(values) if values else 0
    }
    
    return jsonify({
        'original_data': values,
        'statistics': stats
    })

# API路由 - 生成随机数据
@app.route('/api/random')
def generate_random_data():
    data_type = request.args.get('type', 'normal')
    size = int(request.args.get('size', 10))
    
    if data_type == 'normal':
        data = np.random.normal(50, 15, size).tolist()
    elif data_type == 'uniform':
        data = np.random.uniform(0, 100, size).tolist()
    elif data_type == 'exponential':
        data = np.random.exponential(10, size).tolist()
    else:
        data = np.random.normal(50, 15, size).tolist()
    
    return jsonify({
        'type': data_type,
        'data': data
    })

# 错误处理
@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': '资源未找到'}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({'error': '服务器内部错误'}), 500

if __name__ == '__main__':
    # 创建templates目录
    if not os.path.exists('templates'):
        os.makedirs('templates')
    
    app.run(debug=True, host='0.0.0.0', port=5000)