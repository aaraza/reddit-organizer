function initCollapsibles() {
    document.querySelectorAll('.collapsible').forEach(button => {
        button.addEventListener('click', function() {
            this.classList.toggle('active');
            const content = this.nextElementSibling;
            content.style.display = content.style.display === 'block' ? 'none' : 'block';
        });
    });
}

function initSorting() {
    const contentList = document.getElementById('contentList');
    const sortByName = document.getElementById('sortByName');
    const sortByCount = document.getElementById('sortByCount');

    if (!sortByName || !sortByCount) return;

    sortByName.onclick = () => {
        const cards = Array.from(contentList.querySelectorAll('.card'));
        cards.sort((a, b) => a.dataset.subreddit.localeCompare(b.dataset.subreddit));
        cards.forEach(card => contentList.appendChild(card));
    };

    sortByCount.onclick = () => {
        const cards = Array.from(contentList.querySelectorAll('.card'));
        cards.sort((a, b) => b.dataset.count - a.dataset.count);
        cards.forEach(card => contentList.appendChild(card));
    };
}

// Initialize on page load (for cached/server-rendered content)
initCollapsibles();
initSorting();
