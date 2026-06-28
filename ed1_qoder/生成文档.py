# -*- coding: utf-8 -*-
from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
import os

def set_font(run, font_name='宋体', font_size=10.5, bold=False):
    """设置字体"""
    run.font.name = font_name
    run.font.size = Pt(font_size)
    run.bold = bold
    r = run._element
    rPr = r.get_or_add_rPr()
    rFonts = rPr.get_or_add_rFonts()
    rFonts.set(qn('w:eastAsia'), font_name)

def add_centered_text(doc, text, font_size=10.5, bold=False):
    """添加居中文本"""
    para = doc.add_paragraph()
    para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = para.add_run(text)
    set_font(run, '宋体', font_size, bold)
    return para

def add_normal_text(doc, text, font_size=10.5, bold=False, first_indent=True):
    """添加普通文本"""
    para = doc.add_paragraph()
    if first_indent:
        para.paragraph_format.first_line_indent = Inches(0.5)
    run = para.add_run(text)
    set_font(run, '宋体', font_size, bold)
    return para

def generate_task_book(name, sid):
    """生成任务书"""
    doc = Document()
    
    # 标题
    add_centered_text(doc, '', 12)
    add_centered_text(doc, f'学生姓名({sid})', 12)
    add_centered_text(doc, '', 12)
    
    # 表格
    table = doc.add_table(rows=6, cols=2)
    table.style = 'Table Grid'
    
    cells = [
        ('课程名称', '应用软件综合开发实训(软件工程课程设计)'),
        ('设计题目', '个人待办事项管理系统'),
        ('时间安排', '自 2025 年 12 月 8 日至 2025 年 12 月 21 日   共 2 周'),
        ('目的任务', '1、掌握Web前端开发技术，包括HTML5、CSS3和JavaScript的综合应用\n2、理解和实践本地数据存储技术(LocalStorage)的使用\n3、培养软件系统分析、设计和实现的能力\n4、提高问题分析和解决能力，培养良好的编程习惯'),
        ('设计要求及主要内容', '设计要求：\n1、系统界面简洁美观，操作便捷流畅\n2、代码结构清晰，符合前端开发规范\n3、具有良好的用户体验和交互设计\n4、实现数据的持久化存储\n\n主要内容：\n1、实现待办事项的增加、删除、修改、查询功能\n2、实现任务优先级管理(高、中、低)\n3、实现任务状态筛选(全部、未完成、已完成)\n4、实现关键词搜索功能\n5、实现任务统计功能\n6、使用LocalStorage实现数据本地存储\n7、实现响应式界面设计'),
        ('参考资料', '[1] MDN Web文档. JavaScript教程[EB/OL]. https://developer.mozilla.org/zh-CN/docs/Web/JavaScript, 2024\n[2] W3C. HTML5标准规范[S]. 2014\n[3] 阮一峰. ES6标准入门[M]. 第3版. 北京: 电子工业出版社, 2017\n[4] LocalStorage API官方文档[EB/OL]. https://developer.mozilla.org/zh-CN/docs/Web/API/Window/localStorage, 2024\n[5] 张亚飞. Web前端开发技术[M]. 北京: 清华大学出版社, 2020\n[6] 尼古拉斯·泽卡斯. JavaScript高级程序设计[M]. 第4版. 北京: 人民邮电出版社, 2020')
    ]
    
    for i, (title, content) in enumerate(cells):
        table.rows[i].cells[0].text = title
        table.rows[i].cells[1].text = content
    
    # 成绩评定
    doc.add_paragraph()
    add_normal_text(doc, '成绩评定', 10.5, bold=True, first_indent=False)
    add_normal_text(doc, '程序：占60%，从程序实现的功能、完整性、代码质量、算法等几方面评定成绩。', 10.5, False, False)
    add_normal_text(doc, '文档：占40%，主要对课程设计报告的内容完整性、格式规范性等方面进行成绩评定。', 10.5, False, False)
    
    doc.add_paragraph()
    add_normal_text(doc, '指导教师签字                    日期', 10.5, False, False)
    
    doc.save('任务书-个人待办事项管理系统.docx')
    print('✅ 任务书生成成功！')

def generate_design_report(name, sid, cls):
    """生成设计报告"""
    doc = Document()
    
    # 封面
    for _ in range(7):
        doc.add_paragraph()
    
    add_centered_text(doc, '应用软件综合开发实训', 16, True)
    add_centered_text(doc, '(软件工程课程设计)', 16, True)
    
    for _ in range(8):
        doc.add_paragraph()
    
    add_centered_text(doc, '题目：个人待办事项管理系统', 14, True)
    doc.add_paragraph()
    doc.add_paragraph()
    add_centered_text(doc, f'班级：{cls}', 12)
    doc.add_paragraph()
    add_centered_text(doc, f'学号：{sid}', 12)
    doc.add_paragraph()
    add_centered_text(doc, f'姓名：{name}', 12)
    
    doc.add_page_break()
    
    # 摘要
    add_centered_text(doc, '摘 要', 14, True)
    add_centered_text(doc, name, 10.5)
    doc.add_paragraph()
    
    add_normal_text(doc, '目前，随着人们生活节奏的加快和工作任务的日益繁重，如何有效管理个人待办事项成为提高工作效率的关键。本设计开发了一个基于Web技术的个人待办事项管理系统，采用HTML5、CSS3和JavaScript技术实现。系统具有任务管理、优先级分类、状态筛选、关键词搜索等核心功能，通过LocalStorage API实现数据的本地持久化存储。界面设计简洁美观，采用渐变背景和卡片布局，具有良好的用户体验。系统实现了任务的完整生命周期管理，包括创建、编辑、删除和状态更新，并提供实时统计功能。测试结果表明，系统运行稳定，功能完整，能够有效满足个人待办事项管理的需求。', 10.5)
    
    doc.add_paragraph()
    add_normal_text(doc, '关键词：待办事项管理；Web前端；LocalStorage；JavaScript；响应式设计', 10.5, True, False)
    
    doc.add_page_break()
    
    # 目录
    add_centered_text(doc, '目录', 14, True)
    doc.add_paragraph()
    add_normal_text(doc, '1 选题背景 ............................................................... 1', 10.5, False, False)
    add_normal_text(doc, '  1.1 问题描述 ........................................................... 1', 10.5, False, False)
    add_normal_text(doc, '  1.2 技术要求 ........................................................... 1', 10.5, False, False)
    add_normal_text(doc, '  1.3 指导思想 ........................................................... 1', 10.5, False, False)
    add_normal_text(doc, '2 设计分析 ............................................................... 2', 10.5, False, False)
    add_normal_text(doc, '  2.1 功能需求分析 ....................................................... 2', 10.5, False, False)
    add_normal_text(doc, '  2.2 非功能需求分析 ..................................................... 2', 10.5, False, False)
    add_normal_text(doc, '3 程序说明 ............................................................... 3', 10.5, False, False)
    add_normal_text(doc, '  3.1 系统架构设计 ....................................................... 3', 10.5, False, False)
    add_normal_text(doc, '  3.2 数据结构设计 ....................................................... 3', 10.5, False, False)
    add_normal_text(doc, '  3.3 核心功能实现 ....................................................... 3', 10.5, False, False)
    add_normal_text(doc, '4 系统功能模块图、流程图与关键代码 .......................................... 4', 10.5, False, False)
    add_normal_text(doc, '  4.1 系统功能模块图 ..................................................... 4', 10.5, False, False)
    add_normal_text(doc, '  4.2 系统流程图 ......................................................... 4', 10.5, False, False)
    add_normal_text(doc, '  4.3 关键代码分析 ....................................................... 4', 10.5, False, False)
    add_normal_text(doc, '  4.4 操作方法 ........................................................... 5', 10.5, False, False)
    add_normal_text(doc, '5 调试分析 ............................................................... 6', 10.5, False, False)
    add_normal_text(doc, '  5.1 测试环境 ........................................................... 6', 10.5, False, False)
    add_normal_text(doc, '  5.2 功能测试 ........................................................... 6', 10.5, False, False)
    add_normal_text(doc, '  5.3 数据持久化测试 ..................................................... 7', 10.5, False, False)
    add_normal_text(doc, '  5.4 兼容性测试 ......................................................... 7', 10.5, False, False)
    add_normal_text(doc, '6 结论 ................................................................... 8', 10.5, False, False)
    add_normal_text(doc, '  6.1 设计总结 ........................................................... 8', 10.5, False, False)
    add_normal_text(doc, '  6.2 心得体会 ........................................................... 8', 10.5, False, False)
    add_normal_text(doc, '  6.3 改进方向 ........................................................... 8', 10.5, False, False)
    add_normal_text(doc, '参考文献 ................................................................. 9', 10.5, False, False)
    
    doc.add_page_break()
    
    # 1. 选题背景
    add_normal_text(doc, '1 选题背景', 14, True, False)
    
    add_normal_text(doc, '1.1 问题描述', 12, True, False)
    add_normal_text(doc, '在现代快节奏的生活中，人们面临着大量的工作任务和日常事务需要处理。如何有效地管理这些待办事项，确保重要任务不被遗忘，成为提高个人效率的关键问题。传统的纸质记录方式存在容易丢失、不便携带、难以修改等缺点，而现有的一些待办事项管理工具往往功能复杂、界面繁琐，不适合快速使用。', 10.5)
    doc.add_paragraph()
    
    # 插入界面结构示意图
    if os.path.exists('界面结构示意图.png'):
        doc.add_picture('界面结构示意图.png', width=Inches(5.5))
        last_paragraph = doc.paragraphs[-1]
        last_paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    doc.add_paragraph()
    
    add_normal_text(doc, '1.2 技术要求', 12, True, False)
    add_normal_text(doc, '本系统需要实现以下技术要求：(1)采用纯前端技术实现，无需后端服务器支持；(2)界面简洁美观，操作流畅便捷；(3)支持数据本地持久化存储；(4)具有良好的浏览器兼容性；(5)实现响应式设计，适配不同屏幕尺寸。', 10.5)
    
    add_normal_text(doc, '1.3 指导思想', 12, True, False)
    add_normal_text(doc, '本设计以用户体验为中心，遵循简洁、高效、易用的设计原则。采用现代Web前端技术，实现轻量级的待办事项管理系统。通过合理的功能设计和界面布局，帮助用户快速记录、组织和管理日常任务，提高工作效率和生活质量。', 10.5)
    
    # 2. 设计分析
    doc.add_page_break()
    add_normal_text(doc, '2 设计分析', 14, True, False)
    
    add_normal_text(doc, '2.1 功能需求分析', 12, True, False)
    add_normal_text(doc, '系统主要包含以下功能模块：', 10.5)
    add_normal_text(doc, '(1)任务管理模块：实现任务的添加、编辑、删除和状态更新功能。', 10.5, False, False)
    add_normal_text(doc, '(2)优先级管理模块：支持高、中、低三个优先级级别，帮助用户区分任务重要程度。', 10.5, False, False)
    add_normal_text(doc, '(3)筛选与搜索模块：提供按状态筛选(全部、未完成、已完成)和关键词搜索功能。', 10.5, False, False)
    add_normal_text(doc, '(4)统计模块：实时显示总任务数、未完成任务数和已完成任务数。', 10.5, False, False)
    add_normal_text(doc, '(5)数据存储模块：使用LocalStorage实现数据的本地持久化存储。', 10.5, False, False)
    
    add_normal_text(doc, '2.2 非功能需求分析', 12, True, False)
    add_normal_text(doc, '(1)性能需求：系统响应时间应在100ms以内，确保流畅的用户体验。(2)安全需求：实现HTML转义功能，防止XSS攻击。(3)易用性需求：界面简洁直观，操作简单便捷，支持键盘快捷键。(4)兼容性需求：支持Chrome、Firefox、Edge、Safari等主流浏览器。', 10.5)
    
    # 3. 程序说明
    doc.add_page_break()
    add_normal_text(doc, '3 程序说明', 14, True, False)
    
    add_normal_text(doc, '3.1 系统架构设计', 12, True, False)
    add_normal_text(doc, '系统采用前端三层架构设计：(1)表现层(index.html)：负责页面结构和用户界面展示，包含HTML结构和CSS样式；(2)业务逻辑层(app.js)：负责数据处理和业务逻辑实现，包括任务的增删改查、筛选搜索等功能；(3)数据层(LocalStorage)：负责数据的持久化存储和读取。', 10.5)
    
    add_normal_text(doc, '3.2 数据结构设计', 12, True, False)
    add_normal_text(doc, '系统使用JSON格式存储任务数据，每个任务对象包含以下字段：(1)id：唯一标识符，使用时间戳生成；(2)text：任务内容文本；(3)priority：优先级(high/medium/low)；(4)completed：完成状态(true/false)；(5)createdAt：创建时间；(6)updatedAt：更新时间。所有任务存储在数组todos中，通过LocalStorage API持久化到浏览器本地。', 10.5)
    doc.add_paragraph()
    
    # 插入数据结构图
    if os.path.exists('数据结构示意图.png'):
        doc.add_picture('数据结构示意图.png', width=Inches(5.5))
        last_paragraph = doc.paragraphs[-1]
        last_paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    doc.add_paragraph()
    
    add_normal_text(doc, '3.3 核心功能实现', 12, True, False)
    add_normal_text(doc, '(1)添加任务：获取用户输入的任务内容和优先级，创建任务对象并添加到数组，保存到本地存储并刷新界面。(2)编辑任务：点击编辑按钮将任务信息填充到输入框，修改后更新任务对象。(3)删除任务：弹出确认对话框后从数组中移除任务。(4)状态切换：点击复选框切换任务的完成状态。(5)筛选搜索：根据选择的筛选条件和搜索关键词过滤任务列表。(6)数据持久化：每次操作后自动调用saveTodos()函数将数据保存到LocalStorage。', 10.5)
    
    # 4. 系统功能模块图和流程图
    doc.add_page_break()
    add_normal_text(doc, '4 系统功能模块图、流程图与关键代码', 14, True, False)
    
    add_normal_text(doc, '4.1 系统功能模块图', 12, True, False)
    add_normal_text(doc, '系统主要包含五大功能模块：任务管理模块、优先级管理模块、筛选搜索模块、统计模块和数据存储模块。各模块之间通过事件驱动机制协同工作，共同完成待办事项的管理功能。', 10.5)
    doc.add_paragraph()
    
    # 插入系统功能模块图
    if os.path.exists('系统功能模块图.png'):
        doc.add_picture('系统功能模块图.png', width=Inches(5.5))
        last_paragraph = doc.paragraphs[-1]
        last_paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    doc.add_paragraph()
    
    add_normal_text(doc, '4.2 系统流程图', 12, True, False)
    add_normal_text(doc, '用户操作流程：打开系统→加载本地数据→显示任务列表→用户进行操作(添加/编辑/删除/筛选)→更新数据→保存到本地→刷新界面显示。', 10.5)
    doc.add_paragraph()
    
    # 插入系统操作流程图
    if os.path.exists('系统操作流程图.png'):
        doc.add_picture('系统操作流程图.png', width=Inches(4.5))
        last_paragraph = doc.paragraphs[-1]
        last_paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    doc.add_paragraph()
    
    add_normal_text(doc, '4.3 关键代码分析', 12, True, False)
    code_text = '''(1)数据加载函数loadTodos()：从LocalStorage读取已保存的任务数据，如果存在则解析JSON并赋值给todos数组，最后调用renderTodos()渲染界面。

(2)添加任务函数addTodo()：首先验证输入内容是否为空，然后判断是编辑模式还是新增模式。编辑模式下更新现有任务对象，新增模式下创建新任务对象并添加到数组开头。最后保存数据并刷新界面。

(3)渲染函数renderTodos()：获取过滤后的任务列表，如果列表为空则显示空状态提示，否则使用map函数遍历任务数组，为每个任务生成HTML结构并插入到页面中。同时调用updateStats()更新统计信息。

(4)过滤函数getFilteredTodos()：根据当前筛选条件和搜索关键词过滤任务列表。首先按状态筛选(全部/未完成/已完成)，然后根据搜索框输入的关键词进一步过滤。

(5)安全函数escapeHtml()：创建临时div元素，将用户输入的文本赋值给textContent属性，再读取innerHTML，实现HTML标签转义，防止XSS攻击。'''
    add_normal_text(doc, code_text, 10.5)
    
    add_normal_text(doc, '4.4 操作方法', 12, True, False)
    add_normal_text(doc, '使用步骤：(1)直接双击index.html文件在浏览器中打开；(2)在输入框中输入任务内容，选择优先级后点击"添加"按钮或按Enter键；(3)点击任务前的复选框可标记任务完成状态；(4)点击"编辑"按钮可修改任务内容和优先级；(5)点击"删除"按钮可删除任务；(6)使用顶部的筛选按钮可查看不同状态的任务；(7)在搜索框中输入关键词可快速查找任务。', 10.5)
    
    # 5. 调试分析
    doc.add_page_break()
    add_normal_text(doc, '5 调试分析', 14, True, False)
    
    add_normal_text(doc, '5.1 测试环境', 12, True, False)
    add_normal_text(doc, '操作系统：Windows 11；浏览器：Chrome 120、Firefox 121、Edge 120；开发工具：Visual Studio Code。', 10.5)
    
    add_normal_text(doc, '5.2 功能测试', 12, True, False)
    test_text = '''(1)添加任务测试：输入"完成课程设计报告"，选择高优先级，点击添加。预期结果：任务成功添加到列表顶部，显示红色高优先级标签。实际结果：符合预期。

(2)编辑任务测试：点击任务的编辑按钮，修改内容为"完成课程设计文档"，优先级改为中。预期结果：任务内容和优先级更新成功。实际结果：符合预期。

(3)删除任务测试：点击任务的删除按钮，在确认对话框中点击确定。预期结果：任务从列表中移除。实际结果：符合预期。

(4)状态切换测试：点击任务前的复选框。预期结果：任务显示删除线，样式变淡，统计数据更新。实际结果：符合预期。

(5)筛选测试：点击"已完成"按钮。预期结果：只显示已完成的任务。实际结果：符合预期。

(6)搜索测试：在搜索框输入"课程"。预期结果：只显示包含"课程"关键词的任务。实际结果：符合预期。'''
    add_normal_text(doc, test_text, 10.5)
    
    add_normal_text(doc, '5.3 数据持久化测试', 12, True, False)
    add_normal_text(doc, '添加多个任务后关闭浏览器，再次打开页面。预期结果：之前添加的任务仍然存在。实际结果：数据成功保存和加载，符合预期。', 10.5)
    
    add_normal_text(doc, '5.4 兼容性测试', 12, True, False)
    add_normal_text(doc, '在Chrome、Firefox、Edge三种浏览器中测试系统功能。测试结果：所有功能在三种浏览器中均正常运行，界面显示一致，符合预期。', 10.5)
    
    # 6. 结论
    doc.add_page_break()
    add_normal_text(doc, '6 结论', 14, True, False)
    
    add_normal_text(doc, '6.1 设计总结', 12, True, False)
    add_normal_text(doc, '本课程设计成功开发了一个功能完整、界面美观的个人待办事项管理系统。系统采用HTML5、CSS3和JavaScript技术实现，具有任务管理、优先级分类、状态筛选、关键词搜索、数据统计等核心功能。通过LocalStorage API实现了数据的本地持久化存储，用户数据不会因刷新页面而丢失。系统界面采用现代化的渐变设计和卡片布局，交互流畅自然，用户体验良好。', 10.5)
    
    add_normal_text(doc, '6.2 心得体会', 12, True, False)
    add_normal_text(doc, '通过本次课程设计，我深入学习和实践了Web前端开发技术，掌握了HTML、CSS、JavaScript的综合应用。在开发过程中，我学会了如何进行需求分析、系统设计和代码实现，培养了解决实际问题的能力。特别是在数据持久化、用户交互和界面美化方面积累了宝贵的经验。同时也认识到软件开发不仅要实现功能，更要注重用户体验、代码质量和系统安全。这次设计让我对软件工程的完整流程有了更深刻的理解，为今后的学习和工作奠定了良好的基础。', 10.5)
    
    add_normal_text(doc, '6.3 改进方向', 12, True, False)
    add_normal_text(doc, '未来可以在以下方面进行改进：(1)增加任务提醒功能，设置截止日期和闹钟提醒；(2)实现任务分类和标签功能，更好地组织任务；(3)支持云端数据同步，实现多设备访问；(4)开发移动端PWA版本，提供离线访问能力；(5)增加数据导出功能，支持导出为Excel或PDF格式；(6)添加数据统计图表，可视化展示任务完成情况。', 10.5)
    
    # 7. 参考文献
    doc.add_page_break()
    add_normal_text(doc, '参考文献', 14, True, False)
    
    add_normal_text(doc, '[1] MDN Web文档. JavaScript教程[EB/OL]. https://developer.mozilla.org/zh-CN/docs/Web/JavaScript, 2024.', 10.5, False, False)
    add_normal_text(doc, '[2] W3C. HTML5标准规范[S]. 2014.', 10.5, False, False)
    add_normal_text(doc, '[3] 阮一峰. ES6标准入门[M]. 第3版. 北京: 电子工业出版社, 2017.', 10.5, False, False)
    add_normal_text(doc, '[4] LocalStorage API官方文档[EB/OL]. https://developer.mozilla.org/zh-CN/docs/Web/API/Window/localStorage, 2024.', 10.5, False, False)
    add_normal_text(doc, '[5] 张亚飞. Web前端开发技术[M]. 北京: 清华大学出版社, 2020.', 10.5, False, False)
    add_normal_text(doc, '[6] 尼古拉斯·泽卡斯. JavaScript高级程序设计[M]. 第4版. 北京: 人民邮电出版社, 2020.', 10.5, False, False)
    
    doc.save('设计报告-个人待办事项管理系统.docx')
    print('✅ 设计报告生成成功！')

if __name__ == '__main__':
    print('=== 生成课程设计文档 ===\n')
    name = input('请输入姓名: ')
    sid = input('请输入学号: ')
    cls = input('请输入班级: ')
    
    print('\n开始生成文档...\n')
    generate_task_book(name, sid)
    generate_design_report(name, sid, cls)
    print('\n✅ 所有文档生成完成！')
    print('📄 任务书: 任务书-个人待办事项管理系统.docx')
    print('📄 设计报告: 设计报告-个人待办事项管理系统.docx')
