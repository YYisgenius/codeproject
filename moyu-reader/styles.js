// SIMPLIFIED APPROACH: Direct DOM manipulation instead of CSS variables
// This should work more reliably

console.log("🚀 Moyu Reader - Loading injection script");

// Function to apply transparency to all elements
function applyTransparency(opacity) {
    console.log(`📝 Applying opacity: ${opacity}`);

    const backgroundColor = `rgba(255, 255, 255, ${opacity})`;

    // Target body
    if (document.body) {
        document.body.style.backgroundColor = backgroundColor;
        document.body.style.backgroundImage = 'none';
    }

    // Target html
    if (document.documentElement) {
        document.documentElement.style.backgroundColor = backgroundColor;
    }

    // Target all divs
    const allDivs = document.querySelectorAll('div, section, main, article, aside, header, footer, nav');
    allDivs.forEach(el => {
        el.style.backgroundColor = backgroundColor;
        el.style.backgroundImage = 'none';
    });

    console.log(`✓ Applied to ${allDivs.length} elements`);
}

// Make function globally accessible
window.moyuSetOpacity = applyTransparency;

// Apply initial transparency (0 = transparent)
applyTransparency(0);

// Watch for dynamic content
const observer = new MutationObserver(() => {
    // Re-apply current opacity when DOM changes
    if (window.moyuCurrentOpacity !== undefined) {
        applyTransparency(window.moyuCurrentOpacity);
    }
});

observer.observe(document.body || document.documentElement, {
    childList: true,
    subtree: true
});

console.log("✓ Moyu Reader injection complete");
