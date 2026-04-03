const collapsibles = document.querySelectorAll('.collapsible');
collapsibles.forEach(button => {
    button.addEventListener('click', function() {
        this.classList.toggle('active');
        const content = this.nextElementSibling;
        if (content.style.display === 'block') {
            content.style.display = 'none';
        } else {
            content.style.display = 'block';
        }
    });
});

// Sorting Logic
const contentList = document.getElementById('contentList');
const cards = Array.from(document.querySelectorAll('.card'));

// Sort by Subreddit Name
document.getElementById('sortByName').addEventListener('click', () => {
    const sortedCards = cards.sort((a, b) => 
        a.dataset.subreddit.localeCompare(b.dataset.subreddit)
    );
    contentList.innerHTML = '';
    sortedCards.forEach(card => contentList.appendChild(card));
});

// Sort by Number of Saves
document.getElementById('sortByCount').addEventListener('click', () => {
    const sortedCards = cards.sort((a, b) => 
        b.dataset.count - a.dataset.count
    );
    contentList.innerHTML = '';
    sortedCards.forEach(card => contentList.appendChild(card));
});