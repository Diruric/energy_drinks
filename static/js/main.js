// ===== Инициализация при загрузке =====
document.addEventListener('DOMContentLoaded', function() {
    initTheme();
    initParticles();
    initAgeSelector();
    initFilters();
    initFavorites();
    initAnimations();
    initViewToggle();
    updateAllLinks();
});

// ===== Переключение темы =====
function initTheme() {
    const themeToggle = document.getElementById('theme-toggle');
    const savedTheme = localStorage.getItem('theme') || 'dark';
    
    document.documentElement.setAttribute('data-theme', savedTheme);
    updateThemeIcon(savedTheme);
    
    if (themeToggle) {
        themeToggle.addEventListener('click', toggleTheme);
    }
}

function toggleTheme() {
    const currentTheme = document.documentElement.getAttribute('data-theme');
    const newTheme = currentTheme === 'dark' ? 'light' : 'dark';
    
    document.documentElement.setAttribute('data-theme', newTheme);
    localStorage.setItem('theme', newTheme);
    updateThemeIcon(newTheme);
    
    // Анимация переключения
    document.body.style.transition = 'all 0.5s ease';
    setTimeout(() => {
        document.body.style.transition = 'all 0.3s ease';
    }, 500);
}

function updateThemeIcon(theme) {
    const icon = document.querySelector('#theme-toggle i');
    if (icon) {
        icon.className = theme === 'dark' ? 'fas fa-sun' : 'fas fa-moon';
    }
}

// ===== Частицы на фоне =====
function initParticles() {
    const particlesContainer = document.getElementById('particles');
    if (!particlesContainer) return;
    
    const colors = ['#667eea', '#764ba2', '#a29bfe', '#6c5ce7', '#fd79a8'];
    
    for (let i = 0; i < 50; i++) {
        const particle = document.createElement('div');
        particle.className = 'particle';
        
        const size = Math.random() * 5 + 2;
        const color = colors[Math.floor(Math.random() * colors.length)];
        const left = Math.random() * 100;
        const duration = Math.random() * 20 + 10;
        const delay = Math.random() * 10;
        
        particle.style.cssText = `
            width: ${size}px;
            height: ${size}px;
            background: ${color};
            left: ${left}%;
            animation-duration: ${duration}s;
            animation-delay: ${delay}s;
            opacity: ${Math.random() * 0.3};
        `;
        
        particlesContainer.appendChild(particle);
    }
}

// ===== Управление возрастом =====
function initAgeSelector() {
    const ageSelect = document.getElementById('age-select');
    const warningMessage = document.getElementById('age-warning');
    
    if (!ageSelect) return;
    
    // Восстанавливаем сохраненный возраст
    const savedAge = localStorage.getItem('userAge');
    if (savedAge) {
        ageSelect.value = savedAge;
    }
    
    updateAgeWarning(ageSelect.value);
    updateAllLinks();
    
    ageSelect.addEventListener('change', function() {
        const selectedAge = this.value;
        localStorage.setItem('userAge', selectedAge);
        updateAgeWarning(selectedAge);
        updateAllLinks();
        
        // Анимация обновления
        document.querySelectorAll('.drink-card').forEach((card, index) => {
            card.style.animation = 'none';
            card.offsetHeight; // Trigger reflow
            card.style.animation = `fadeInUp 0.6s ease forwards ${index * 0.05}s`;
        });
    });
}

function updateAgeWarning(age) {
    const warningMessage = document.getElementById('age-warning');
    if (!warningMessage) return;
    
    if (age === '10-12' || age === '13-15') {
        warningMessage.style.display = 'flex';
        warningMessage.querySelector('span').textContent = 
            age === '10-12' 
                ? 'Внимание: Энергетики категорически не рекомендуются для детей 10-12 лет!'
                : 'Внимание: Энергетики не рекомендуются для подростков 13-15 лет!';
    } else {
        warningMessage.style.display = 'none';
    }
}

function updateAllLinks() {
    const selectedAge = document.getElementById('age-select')?.value || '18-25';
    
    document.querySelectorAll('.btn-more, .btn-quick-view').forEach(btn => {
        const href = btn.getAttribute('href');
        if (href && href.includes('/drink/')) {
            const baseUrl = href.split('?')[0];
            btn.href = `${baseUrl}?age=${selectedAge}`;
        }
    });
}

// ===== Фильтрация и сортировка =====
function initFilters() {
    const filterBtns = document.querySelectorAll('.filter-btn');
    const sortSelect = document.getElementById('sort-select');
    
    if (filterBtns.length === 0) return;
    
    filterBtns.forEach(btn => {
        btn.addEventListener('click', function() {
            filterBtns.forEach(b => b.classList.remove('active'));
            this.classList.add('active');
            
            const category = this.dataset.category;
            filterDrinks(category);
        });
    });
    
    if (sortSelect) {
        sortSelect.addEventListener('change', function() {
            sortDrinks(this.value);
        });
        
        // Восстановить сохраненную сортировку
        const savedSort = localStorage.getItem('sortBy');
        if (savedSort) {
            sortSelect.value = savedSort;
        }
    }
}

function filterDrinks(category) {
    const cards = document.querySelectorAll('.drink-card');
    
    cards.forEach(card => {
        const cardCategory = card.dataset.category;
        if (category === 'all' || cardCategory === category) {
            card.style.display = 'block';
            card.classList.add('animate-in');
        } else {
            card.style.display = 'none';
            card.classList.remove('animate-in');
        }
    });
    
    localStorage.setItem('filterCategory', category);
}

function sortDrinks(sortBy) {
    const grid = document.getElementById('drinks-grid');
    if (!grid) return;
    
    const cards = Array.from(grid.querySelectorAll('.drink-card'));
    
    cards.sort((a, b) => {
        switch(sortBy) {
            case 'name':
                return a.querySelector('.drink-name').textContent.localeCompare(
                    b.querySelector('.drink-name').textContent
                );
            case 'harm':
                const harmA = parseInt(a.querySelector('.harm-value').textContent);
                const harmB = parseInt(b.querySelector('.harm-value').textContent);
                return harmA - harmB;
            case 'rating':
                const ratingA = parseFloat(a.querySelector('.drink-rating')?.textContent || 0);
                const ratingB = parseFloat(b.querySelector('.drink-rating')?.textContent || 0);
                return ratingB - ratingA;
            case 'caffeine':
                const caffeineA = parseInt(a.querySelector('.caffeine')?.textContent || 0);
                const caffeineB = parseInt(b.querySelector('.caffeine')?.textContent || 0);
                return caffeineB - caffeineA;
            default:
                return 0;
        }
    });
    
    // Перемещаем отсортированные карточки
    cards.forEach(card => grid.appendChild(card));
    
    localStorage.setItem('sortBy', sortBy);
}

// ===== Переключение вида (сетка/список) =====
function initViewToggle() {
    const viewBtns = document.querySelectorAll('.view-btn');
    const grid = document.getElementById('drinks-grid');
    
    if (!viewBtns.length || !grid) return;
    
    const savedView = localStorage.getItem('viewMode') || 'grid';
    setView(savedView);
    
    viewBtns.forEach(btn => {
        btn.addEventListener('click', function() {
            viewBtns.forEach(b => b.classList.remove('active'));
            this.classList.add('active');
            setView(this.dataset.view);
        });
        
        if (btn.dataset.view === savedView) {
            btn.classList.add('active');
        }
    });
}

function setView(view) {
    const grid = document.getElementById('drinks-grid');
    if (!grid) return;
    
    if (view === 'list') {
        grid.classList.add('list-view');
    } else {
        grid.classList.remove('list-view');
    }
    
    localStorage.setItem('viewMode', view);
}

// ===== Избранное =====
function initFavorites() {
    updateFavoritesCount();
    updateFavoriteButtons();
    
    const btnFavorites = document.getElementById('btn-favorites');
    if (btnFavorites) {
        btnFavorites.addEventListener('click', showFavorites);
    }
    
    // Закрытие модального окна
    document.addEventListener('click', function(e) {
        if (e.target.classList.contains('modal')) {
            closeFavorites();
        }
    });
}

function toggleFavorite(drinkId) {
    let favorites = getFavorites();
    const index = favorites.indexOf(drinkId);
    
    if (index > -1) {
        favorites.splice(index, 1);
    } else {
        favorites.push(drinkId);
        // Анимация добавления
        showNotification('Добавлено в избранное!');
    }
    
    localStorage.setItem('favorites', JSON.stringify(favorites));
    updateFavoritesCount();
    updateFavoriteButtons();
}

function getFavorites() {
    return JSON.parse(localStorage.getItem('favorites') || '[]');
}

function updateFavoritesCount() {
    const count = getFavorites().length;
    const countElement = document.getElementById('favorites-count');
    if (countElement) {
        countElement.textContent = count;
        if (count > 0) {
            countElement.style.display = 'inline-block';
        } else {
            countElement.style.display = 'none';
        }
    }
}

function updateFavoriteButtons() {
    const favorites = getFavorites();
    
    document.querySelectorAll('.favorite-btn').forEach(btn => {
        const card = btn.closest('.drink-card');
        if (!card) return;
        
        const drinkId = parseInt(card.dataset.drinkId);
        const icon = btn.querySelector('i');
        
        if (favorites.includes(drinkId)) {
            btn.classList.add('active');
            if (icon) icon.className = 'fas fa-star';
        } else {
            btn.classList.remove('active');
            if (icon) icon.className = 'far fa-star';
        }
    });
}

function showFavorites() {
    const modal = document.getElementById('favorites-modal');
    const favoritesList = document.getElementById('favorites-list');
    const favorites = getFavorites();
    
    if (!modal || !favoritesList) return;
    
    if (favorites.length === 0) {
        favoritesList.innerHTML = '<p class="empty-message">Нет избранных напитков</p>';
    } else {
        favoritesList.innerHTML = favorites.map(id => {
            const card = document.querySelector(`[data-drink-id="${id}"]`);
            if (!card) return '';
            
            const name = card.querySelector('.drink-name')?.textContent || '';
            const image = card.querySelector('img')?.src || '';
            const brand = card.querySelector('.drink-brand')?.textContent || '';
            
            return `
                <div class="favorite-item" style="display: flex; align-items: center; gap: 15px; padding: 10px; margin-bottom: 10px; background: var(--bg-primary); border-radius: 10px;">
                    <img src="${image}" alt="${name}" style="width: 50px; height: 50px; object-fit: cover; border-radius: 10px;">
                    <div style="flex: 1;">
                        <strong>${name}</strong>
                        <p style="color: var(--text-secondary); font-size: 0.9em;">${brand}</p>
                    </div>
                    <a href="/drink/${id}" class="btn-more" style="width: auto; padding: 8px 15px;">Смотреть</a>
                    <button onclick="toggleFavorite(${id}); showFavorites();" style="background: none; border: none; color: #e74c3c; cursor: pointer; font-size: 1.2em;">
                        <i class="fas fa-trash"></i>
                    </button>
                </div>
            `;
        }).join('');
    }
    
    modal.classList.add('active');
}

function closeFavorites() {
    const modal = document.getElementById('favorites-modal');
    if (modal) {
        modal.classList.remove('active');
    }
}

// ===== Уведомления =====
function showNotification(message) {
    const notification = document.createElement('div');
    notification.style.cssText = `
        position: fixed;
        top: 20px;
        right: 20px;
        background: var(--gradient-primary);
        color: white;
        padding: 15px 25px;
        border-radius: 12px;
        box-shadow: var(--shadow);
        z-index: 2000;
        animation: slideInRight 0.3s ease;
        font-weight: 500;
    `;
    notification.textContent = message;
    document.body.appendChild(notification);
    
    setTimeout(() => {
        notification.style.animation = 'slideOutRight 0.3s ease forwards';
        setTimeout(() => notification.remove(), 300);
    }, 2000);
}

// Добавляем стили для уведомлений
const notificationStyles = document.createElement('style');
notificationStyles.textContent = `
    @keyframes slideInRight {
        from { transform: translateX(100%); opacity: 0; }
        to { transform: translateX(0); opacity: 1; }
    }
    @keyframes slideOutRight {
        from { transform: translateX(0); opacity: 1; }
        to { transform: translateX(100%); opacity: 0; }
    }
`;
document.head.appendChild(notificationStyles);

// ===== Анимации =====
function initAnimations() {
    // Анимация при скролле
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('animate-in');
                observer.unobserve(entry.target);
            }
        });
    }, {
        threshold: 0.1
    });
    
    document.querySelectorAll('.drink-card, .stat-card, .ingredient-item').forEach(el => {
        observer.observe(el);
    });
    
    // Анимация шкалы вреда
    setTimeout(animateHarmMeters, 500);
    
    // Анимация счетчиков в герой секции
    animateHeroStats();
}

function animateHarmMeters() {
    document.querySelectorAll('.harm-fill').forEach(fill => {
        const harmValue = parseInt(fill.parentElement.parentElement.querySelector('.harm-value')?.textContent || '0');
        const targetWidth = harmValue * 10;
        fill.style.width = targetWidth + '%';
    });
}

function animateHeroStats() {
    document.querySelectorAll('.stat-number').forEach(stat => {
        const target = parseInt(stat.textContent);
        if (isNaN(target)) return;
        
        let current = 0;
        const increment = target / 30;
        const timer = setInterval(() => {
            current += increment;
            if (current >= target) {
                current = target;
                clearInterval(timer);
            }
            stat.textContent = Math.floor(current);
        }, 50);
    });
}

// ===== Параллакс эффект =====
document.addEventListener('mousemove', function(e) {
    const cards = document.querySelectorAll('.drink-card:hover');
    
    cards.forEach(card => {
        const rect = card.getBoundingClientRect();
        const x = e.clientX - rect.left;
        const y = e.clientY - rect.top;
        const centerX = rect.width / 2;
        const centerY = rect.height / 2;
        
        const rotateX = (y - centerY) / centerY * -5;
        const rotateY = (x - centerX) / centerX * 5;
        
        card.style.transform = `perspective(1000px) rotateX(${rotateX}deg) rotateY(${rotateY}deg) translateY(-10px)`;
    });
});

// Сброс трансформации при уходе мыши
document.addEventListener('mouseleave', function() {
    document.querySelectorAll('.drink-card').forEach(card => {
        card.style.transform = '';
    });
}, true);

// ===== Поиск по названию =====
// Добавляем поле поиска динамически
function addSearchField() {
    const controlsBar = document.querySelector('.controls-bar');
    if (!controlsBar) return;
    
    const searchContainer = document.createElement('div');
    searchContainer.className = 'search-container';
    searchContainer.style.cssText = `
        display: flex;
        align-items: center;
        gap: 10px;
        background: var(--bg-secondary);
        padding: 5px 15px;
        border-radius: 25px;
        border: 2px solid var(--border-color);
    `;
    
    searchContainer.innerHTML = `
        <i class="fas fa-search" style="color: var(--text-secondary);"></i>
        <input type="text" id="search-input" placeholder="Поиск напитка..." 
               style="border: none; background: none; outline: none; padding: 10px; font-family: 'Montserrat', sans-serif; color: var(--text-primary); width: 200px;">
    `;
    
    controlsBar.insertBefore(searchContainer, controlsBar.firstChild);
    
    const searchInput = document.getElementById('search-input');
    if (searchInput) {
        searchInput.addEventListener('input', function() {
            searchDrinks(this.value);
        });
    }
}

function searchDrinks(query) {
    const cards = document.querySelectorAll('.drink-card');
    const lowerQuery = query.toLowerCase();
    
    cards.forEach(card => {
        const name = card.querySelector('.drink-name')?.textContent.toLowerCase() || '';
        const brand = card.querySelector('.drink-brand')?.textContent.toLowerCase() || '';
        
        if (name.includes(lowerQuery) || brand.includes(lowerQuery)) {
            card.style.display = 'block';
            card.classList.add('animate-in');
        } else {
            card.style.display = 'none';
            card.classList.remove('animate-in');
        }
    });
}

// ===== Сравнение напитков =====
function addToComparison(drinkId) {
    let compareList = JSON.parse(localStorage.getItem('compareList') || '[]');
    
    if (compareList.includes(drinkId)) {
        compareList = compareList.filter(id => id !== drinkId);
        showNotification('Убрано из сравнения');
    } else {
        if (compareList.length >= 4) {
            showNotification('Максимум 4 напитка для сравнения!');
            return;
        }
        compareList.push(drinkId);
        showNotification('Добавлено в сравнение');
    }
    
    localStorage.setItem('compareList', JSON.stringify(compareList));
    updateCompareButtons();
}

function updateCompareButtons() {
    const compareList = JSON.parse(localStorage.getItem('compareList') || '[]');
    // Здесь можно обновить UI кнопок сравнения
}

// ===== Инициализация дополнительных функций =====
document.addEventListener('DOMContentLoaded', function() {
    addSearchField();
    
    // Обработка клавиши Escape для закрытия модальных окон
    document.addEventListener('keydown', function(e) {
        if (e.key === 'Escape') {
            closeFavorites();
        }
    });
    
    // Добавляем кнопки сравнения на карточки
    document.querySelectorAll('.drink-card').forEach(card => {
        const actionsContainer = card.querySelector('.card-content');
        if (!actionsContainer) return;
        
        const compareBtn = document.createElement('button');
        compareBtn.className = 'compare-btn';
        compareBtn.innerHTML = '<i class="fas fa-balance-scale"></i> Сравнить';
        compareBtn.style.cssText = `
            background: var(--bg-primary);
            color: var(--text-secondary);
            border: 1px solid var(--border-color);
            padding: 8px 15px;
            border-radius: 15px;
            cursor: pointer;
            font-family: 'Montserrat', sans-serif;
            font-size: 0.9em;
            margin-top: 10px;
            width: 100%;
            transition: all 0.3s ease;
        `;
        
        const drinkId = parseInt(card.dataset.drinkId);
        compareBtn.addEventListener('click', function(e) {
            e.preventDefault();
            e.stopPropagation();
            addToComparison(drinkId);
        });
        
        const btnMore = actionsContainer.querySelector('.btn-more');
        if (btnMore) {
            btnMore.parentNode.insertBefore(compareBtn, btnMore.nextSibling);
        }
    });
});