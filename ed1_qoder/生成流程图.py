# -*- coding: utf-8 -*-
"""
生成设计报告中的流程图和模块图
使用 matplotlib 和 graphviz 风格绘制专业图表
"""
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import matplotlib.lines as mlines

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'Arial Unicode MS']
plt.rcParams['axes.unicode_minus'] = False

def create_module_diagram():
    """创建系统功能模块图"""
    fig, ax = plt.subplots(1, 1, figsize=(10, 8))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.axis('off')
    
    # 颜色方案
    main_color = '#667eea'
    module_color = '#764ba2'
    text_color = '#333333'
    
    # 主系统框
    main_box = FancyBboxPatch((2.5, 8), 5, 1, 
                              boxstyle="round,pad=0.1", 
                              edgecolor=main_color, 
                              facecolor='#f0f0ff',
                              linewidth=2.5)
    ax.add_patch(main_box)
    ax.text(5, 8.5, '个人待办事项管理系统', 
            ha='center', va='center', fontsize=14, weight='bold', color=text_color)
    
    # 第一层模块 - 任务管理、优先级管理、筛选搜索
    modules_1 = [
        (1.5, 5.5, '任务管理\n模块'),
        (4, 5.5, '优先级管理\n模块'),
        (6.5, 5.5, '筛选搜索\n模块')
    ]
    
    for x, y, text in modules_1:
        box = FancyBboxPatch((x-0.7, y-0.4), 1.4, 0.8,
                            boxstyle="round,pad=0.08",
                            edgecolor=module_color,
                            facecolor='#e8e4f3',
                            linewidth=2)
        ax.add_patch(box)
        ax.text(x, y, text, ha='center', va='center', fontsize=10, weight='bold', color=text_color)
    
    # 第二层模块 - 统计模块、数据存储模块
    modules_2 = [
        (2.5, 2.5, '统计\n模块'),
        (5.5, 2.5, '数据存储\n模块')
    ]
    
    for x, y, text in modules_2:
        box = FancyBboxPatch((x-0.7, y-0.4), 1.4, 0.8,
                            boxstyle="round,pad=0.08",
                            edgecolor=module_color,
                            facecolor='#e8e4f3',
                            linewidth=2)
        ax.add_patch(box)
        ax.text(x, y, text, ha='center', va='center', fontsize=10, weight='bold', color=text_color)
    
    # 绘制直线箭头（不使用弯曲）
    arrow_props = dict(arrowstyle='->', lw=2.5, color=main_color, shrinkA=0, shrinkB=0)
    
    # 主系统到第一层模块（直线）
    ax.annotate('', xy=(1.5, 5.9), xytext=(5, 8),
                arrowprops=dict(arrowstyle='->', lw=2.5, color=main_color))
    ax.annotate('', xy=(4, 5.9), xytext=(5, 8),
                arrowprops=dict(arrowstyle='->', lw=2.5, color=main_color))
    ax.annotate('', xy=(6.5, 5.9), xytext=(5, 8),
                arrowprops=dict(arrowstyle='->', lw=2.5, color=main_color))
    
    # 第一层模块到第二层（直线）
    ax.annotate('', xy=(2.5, 2.9), xytext=(1.5, 5.1),
                arrowprops=dict(arrowstyle='->', lw=2.5, color=main_color))
    ax.annotate('', xy=(4, 2.9), xytext=(4, 5.1),
                arrowprops=dict(arrowstyle='->', lw=2.5, color=main_color))
    ax.annotate('', xy=(5.5, 2.9), xytext=(6.5, 5.1),
                arrowprops=dict(arrowstyle='->', lw=2.5, color=main_color))
    
    # 第二层模块之间的连接
    ax.plot([3.2, 4.8], [2.5, 2.5], color=main_color, lw=2.5, linestyle='--', alpha=0.5)
    
    plt.title('图4-1 系统功能模块图', fontsize=12, weight='bold', pad=20, color=text_color)
    plt.tight_layout()
    plt.savefig('系统功能模块图.png', dpi=300, bbox_inches='tight', facecolor='white')
    print('✅ 系统功能模块图生成成功: 系统功能模块图.png')
    plt.close()

def create_flow_diagram():
    """创建系统操作流程图"""
    fig, ax = plt.subplots(1, 1, figsize=(8, 12))
    ax.set_xlim(0, 8)
    ax.set_ylim(0, 14)
    ax.axis('off')
    
    # 颜色方案
    start_color = '#4CAF50'
    process_color = '#667eea'
    arrow_color = '#764ba2'
    text_color = '#333333'
    
    # 流程节点定义 (x, y, text, color)
    nodes = [
        (4, 13, '开始', start_color),
        (4, 11.5, '加载本地数据', process_color),
        (4, 10, '显示任务列表', process_color),
        (4, 8.5, '用户操作\n(添加/编辑/删除/筛选)', process_color),
        (4, 7, '更新数据', process_color),
        (4, 5.5, '保存到本地存储', process_color),
        (4, 4, '刷新界面显示', process_color),
        (4, 2.5, '继续使用', process_color)
    ]
    
    # 绘制节点
    for x, y, text, color in nodes:
        if '开始' in text or '继续' in text:
            # 椭圆形
            box = mpatches.Ellipse((x, y), 1.5, 0.6,
                                  edgecolor=color,
                                  facecolor='#f0f0ff',
                                  linewidth=2.5)
        else:
            # 圆角矩形
            box = FancyBboxPatch((x-0.9, y-0.35), 1.8, 0.7,
                                boxstyle="round,pad=0.08",
                                edgecolor=color,
                                facecolor='#f0f0ff',
                                linewidth=2.5)
        ax.add_patch(box)
        ax.text(x, y, text, ha='center', va='center', 
               fontsize=10, weight='bold', color=text_color)
    
    # 绘制直线箭头
    for i in range(len(nodes) - 1):
        x1, y1, _, _ = nodes[i]
        x2, y2, _, _ = nodes[i + 1]
        
        # 计算箭头起点和终点
        start_y = y1 - 0.4
        end_y = y2 + 0.4
        
        # 使用annotate绘制直线箭头
        ax.annotate('', xy=(x2, end_y), xytext=(x1, start_y),
                   arrowprops=dict(arrowstyle='->', lw=2.5, color=arrow_color))
    
    # 从"继续使用"返回到"显示任务列表"的循环箭头（使用直线+弧线）
    # 右侧竖线
    ax.plot([5.2, 5.2], [2.5, 10], color=arrow_color, lw=2.5, linestyle='--', alpha=0.7)
    # 顶部箭头
    ax.annotate('', xy=(4.9, 10), xytext=(5.2, 10),
               arrowprops=dict(arrowstyle='->', lw=2.5, color=arrow_color))
    
    plt.title('图4-2 系统主要操作流程图', fontsize=12, weight='bold', pad=20, color=text_color)
    plt.tight_layout()
    plt.savefig('系统操作流程图.png', dpi=300, bbox_inches='tight', facecolor='white')
    print('✅ 系统操作流程图生成成功: 系统操作流程图.png')
    plt.close()

def create_data_structure_diagram():
    """创建数据结构示意图"""
    fig, ax = plt.subplots(1, 1, figsize=(10, 6))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 6)
    ax.axis('off')
    
    # 颜色方案
    title_color = '#667eea'
    field_color = '#764ba2'
    text_color = '#333333'
    
    # 主标题
    ax.text(5, 5.5, 'Todo 任务对象数据结构', 
           ha='center', va='center', fontsize=13, weight='bold', color=title_color)
    
    # 数据字段
    fields = [
        ('id', '唯一标识符 (时间戳)'),
        ('text', '任务内容文本'),
        ('priority', '优先级 (high/medium/low)'),
        ('completed', '完成状态 (true/false)'),
        ('createdAt', '创建时间'),
        ('updatedAt', '更新时间')
    ]
    
    # 绘制表格
    y_start = 4.5
    for i, (field, desc) in enumerate(fields):
        y = y_start - i * 0.7
        
        # 字段名框
        box1 = FancyBboxPatch((1.5, y-0.25), 2, 0.5,
                             boxstyle="round,pad=0.05",
                             edgecolor=field_color,
                             facecolor='#e8e4f3',
                             linewidth=2)
        ax.add_patch(box1)
        ax.text(2.5, y, field, ha='center', va='center', 
               fontsize=10, weight='bold', color=text_color, family='monospace')
        
        # 描述框
        box2 = FancyBboxPatch((3.7, y-0.25), 4.8, 0.5,
                             boxstyle="round,pad=0.05",
                             edgecolor='#cccccc',
                             facecolor='#ffffff',
                             linewidth=1.5)
        ax.add_patch(box2)
        ax.text(6.1, y, desc, ha='center', va='center', 
               fontsize=9, color=text_color)
    
    # 添加示例
    ax.text(5, 0.5, '存储方式: LocalStorage (JSON 格式)', 
           ha='center', va='center', fontsize=10, 
           style='italic', color='#666666',
           bbox=dict(boxstyle='round,pad=0.5', facecolor='#fff9e6', 
                    edgecolor='#ffd700', linewidth=1.5))
    
    plt.title('图3-1 任务数据结构示意图', fontsize=12, weight='bold', pad=20, color=text_color)
    plt.tight_layout()
    plt.savefig('数据结构示意图.png', dpi=300, bbox_inches='tight', facecolor='white')
    print('✅ 数据结构示意图生成成功: 数据结构示意图.png')
    plt.close()

def create_interface_diagram():
    """创建界面结构示意图"""
    fig, ax = plt.subplots(1, 1, figsize=(10, 8))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.axis('off')
    
    # 颜色方案
    header_color = '#667eea'
    section_color = '#764ba2'
    text_color = '#333333'
    
    # 整体框架
    main_frame = FancyBboxPatch((0.5, 0.5), 9, 9,
                               boxstyle="round,pad=0.1",
                               edgecolor='#cccccc',
                               facecolor='#fafafa',
                               linewidth=2)
    ax.add_patch(main_frame)
    
    # 标题栏
    header = FancyBboxPatch((0.7, 8.3), 8.6, 1,
                           boxstyle="round,pad=0.08",
                           edgecolor=header_color,
                           facecolor='#e8e4f3',
                           linewidth=2.5)
    ax.add_patch(header)
    ax.text(5, 8.8, '待办事项管理系统', ha='center', va='center',
           fontsize=13, weight='bold', color=text_color)
    
    # 输入区域
    input_area = FancyBboxPatch((0.7, 6.5), 8.6, 1.5,
                               boxstyle="round,pad=0.08",
                               edgecolor=section_color,
                               facecolor='#ffffff',
                               linewidth=2)
    ax.add_patch(input_area)
    ax.text(1.2, 7.7, '输入区域', ha='left', va='center',
           fontsize=10, weight='bold', color=section_color)
    ax.text(5, 7.2, '任务输入框 | 优先级选择 | [添加按钮]', ha='center', va='center',
           fontsize=9, color=text_color)
    ax.text(5, 6.8, '搜索框     [全部] [未完成] [已完成]', ha='center', va='center',
           fontsize=9, color=text_color)
    
    # 统计区域
    stats_area = FancyBboxPatch((0.7, 5.2), 8.6, 1,
                               boxstyle="round,pad=0.08",
                               edgecolor='#4CAF50',
                               facecolor='#f0fff0',
                               linewidth=2)
    ax.add_patch(stats_area)
    ax.text(2.5, 5.7, '总任务: 10', ha='center', va='center',
           fontsize=9, weight='bold', color='#667eea')
    ax.text(5, 5.7, '未完成: 6', ha='center', va='center',
           fontsize=9, weight='bold', color='#ff9800')
    ax.text(7.5, 5.7, '已完成: 4', ha='center', va='center',
           fontsize=9, weight='bold', color='#4CAF50')
    
    # 任务列表区域
    list_area = FancyBboxPatch((0.7, 1), 8.6, 4,
                              boxstyle="round,pad=0.08",
                              edgecolor=section_color,
                              facecolor='#ffffff',
                              linewidth=2)
    ax.add_patch(list_area)
    ax.text(1.2, 4.7, '任务列表', ha='left', va='center',
           fontsize=10, weight='bold', color=section_color)
    
    # 示例任务项（不使用emoji）
    task_items = [
        (4.2, '[✓] 完成课程设计报告  [高]  [编辑] [删除]'),
        (3.6, '[ ] 准备项目答辩PPT  [中]  [编辑] [删除]'),
        (3.0, '[ ] 复习数据结构知识  [低]  [编辑] [删除]')
    ]
    
    for y, text in task_items:
        ax.text(1.5, y, text, ha='left', va='center',
               fontsize=8, color=text_color)
    
    plt.title('图1-1 系统界面结构示意图', fontsize=12, weight='bold', pad=20, color=text_color)
    plt.tight_layout()
    plt.savefig('界面结构示意图.png', dpi=300, bbox_inches='tight', facecolor='white')
    print('✅ 界面结构示意图生成成功: 界面结构示意图.png')
    plt.close()

if __name__ == '__main__':
    print('=== 开始生成设计报告图表 ===\n')
    
    try:
        create_module_diagram()
        create_flow_diagram()
        create_data_structure_diagram()
        create_interface_diagram()
        
        print('\n✅ 所有图表生成完成！')
        print('\n生成的图片文件：')
        print('  📊 系统功能模块图.png')
        print('  📊 系统操作流程图.png')
        print('  📊 数据结构示意图.png')
        print('  📊 界面结构示意图.png')
        print('\n提示：这些图片将自动插入到设计报告中')
        
    except Exception as e:
        print(f'\n❌ 生成图表时出错: {e}')
        print('请确保已安装 matplotlib: pip install matplotlib')
