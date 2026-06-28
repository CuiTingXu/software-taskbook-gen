// 待办事项数据存储
let todos = [];
let currentFilter = 'all';
let editingId = null;

// 从本地存储加载数据
function loadTodos() {
    const savedTodos = localStorage.getItem('todos');
    if (savedTodos) {
        todos = JSON.parse(savedTodos);
    }
    renderTodos();
}

// 保存到本地存储
function saveTodos() {
    localStorage.setItem('todos', JSON.stringify(todos));
}

// 添加待办事项
function addTodo() {
    const input = document.getElementById('todoInput');
    const priority = document.getElementById('prioritySelect').value;
    const text = input.value.trim();

    if (text === '') {
        alert('请输入待办事项内容！');
        return;
    }

    if (editingId !== null) {
        // 编辑模式
        const todo = todos.find(t => t.id === editingId);
        if (todo) {
            todo.text = text;
            todo.priority = priority;
            todo.updatedAt = new Date().toISOString();
        }
        editingId = null;
        document.getElementById('addBtn').textContent = '添加';
    } else {
        // 新增模式
        const newTodo = {
            id: Date.now(),
            text: text,
            priority: priority,
            completed: false,
            createdAt: new Date().toISOString(),
            updatedAt: new Date().toISOString()
        };
        todos.unshift(newTodo);
    }

    input.value = '';
    saveTodos();
    renderTodos();
}

// 切换完成状态
function toggleTodo(id) {
    const todo = todos.find(t => t.id === id);
    if (todo) {
        todo.completed = !todo.completed;
        todo.updatedAt = new Date().toISOString();
        saveTodos();
        renderTodos();
    }
}

// 删除待办事项
function deleteTodo(id) {
    if (confirm('确定要删除这条待办事项吗？')) {
        todos = todos.filter(t => t.id !== id);
        saveTodos();
        renderTodos();
    }
}

// 编辑待办事项
function editTodo(id) {
    const todo = todos.find(t => t.id === id);
    if (todo) {
        document.getElementById('todoInput').value = todo.text;
        document.getElementById('prioritySelect').value = todo.priority;
        document.getElementById('addBtn').textContent = '更新';
        editingId = id;
        document.getElementById('todoInput').focus();
    }
}

// 设置过滤器
function setFilter(filter) {
    currentFilter = filter;
    
    // 更新按钮样式
    const buttons = document.querySelectorAll('.filter-btn');
    buttons.forEach(btn => btn.classList.remove('active'));
    event.target.classList.add('active');
    
    renderTodos();
}

// 过滤待办事项
function filterTodos() {
    renderTodos();
}

// 获取过滤后的待办事项
function getFilteredTodos() {
    let filtered = [...todos];
    
    // 按状态过滤
    if (currentFilter === 'active') {
        filtered = filtered.filter(t => !t.completed);
    } else if (currentFilter === 'completed') {
        filtered = filtered.filter(t => t.completed);
    }
    
    // 按搜索词过滤
    const searchText = document.getElementById('searchInput').value.toLowerCase();
    if (searchText) {
        filtered = filtered.filter(t => t.text.toLowerCase().includes(searchText));
    }
    
    return filtered;
}

// 渲染待办事项列表
function renderTodos() {
    const todoList = document.getElementById('todoList');
    const filtered = getFilteredTodos();
    
    if (filtered.length === 0) {
        todoList.innerHTML = `
            <div class="empty-state">
                <p>${currentFilter === 'completed' ? '还没有已完成的任务' : 
                    currentFilter === 'active' ? '太棒了！所有任务都已完成' : 
                    '暂无待办事项，开始添加吧！'}</p>
            </div>
        `;
    } else {
        todoList.innerHTML = filtered.map(todo => `
            <div class="todo-item ${todo.completed ? 'completed' : ''}">
                <input type="checkbox" 
                       class="todo-checkbox" 
                       ${todo.completed ? 'checked' : ''} 
                       onchange="toggleTodo(${todo.id})">
                <div class="todo-content">
                    <div class="todo-title ${todo.completed ? 'completed' : ''}">${escapeHtml(todo.text)}</div>
                    <div class="todo-meta">
                        <span class="priority-badge priority-${todo.priority}">
                            ${getPriorityText(todo.priority)}
                        </span>
                        <span>创建于 ${formatDate(todo.createdAt)}</span>
                    </div>
                </div>
                <div class="todo-actions">
                    <button class="btn-edit" onclick="editTodo(${todo.id})">编辑</button>
                    <button class="btn-delete" onclick="deleteTodo(${todo.id})">删除</button>
                </div>
            </div>
        `).join('');
    }
    
    updateStats();
}

// 更新统计信息
function updateStats() {
    const total = todos.length;
    const completed = todos.filter(t => t.completed).length;
    const active = total - completed;
    
    document.getElementById('totalCount').textContent = total;
    document.getElementById('activeCount').textContent = active;
    document.getElementById('completedCount').textContent = completed;
}

// 获取优先级文本
function getPriorityText(priority) {
    const map = {
        'high': '高优先级',
        'medium': '中优先级',
        'low': '低优先级'
    };
    return map[priority] || priority;
}

// 格式化日期
function formatDate(dateString) {
    const date = new Date(dateString);
    const now = new Date();
    const diff = now - date;
    const minutes = Math.floor(diff / 60000);
    const hours = Math.floor(diff / 3600000);
    const days = Math.floor(diff / 86400000);
    
    if (minutes < 1) return '刚刚';
    if (minutes < 60) return `${minutes}分钟前`;
    if (hours < 24) return `${hours}小时前`;
    if (days < 7) return `${days}天前`;
    
    return date.toLocaleDateString('zh-CN', {
        year: 'numeric',
        month: '2-digit',
        day: '2-digit'
    });
}

// HTML转义，防止XSS攻击
function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

// 回车键添加
document.addEventListener('DOMContentLoaded', function() {
    const input = document.getElementById('todoInput');
    input.addEventListener('keypress', function(e) {
        if (e.key === 'Enter') {
            addTodo();
        }
    });
    
    // 加载数据
    loadTodos();
});
