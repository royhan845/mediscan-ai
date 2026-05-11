document.addEventListener('DOMContentLoaded', () => {
    
    // 1. Logika Animasi Masuk (Fade Up)
    const animatedElements = document.querySelectorAll('.animate-fade-up');
    animatedElements.forEach((el, index) => {
        el.style.animationDelay = `${index * 0.15}s`;
    });

    // Pilih form di halaman
    const form = document.querySelector('form');
    
    if (form) {
        // --- Auto-fill data dari Session Storage ---
        const formElements = form.querySelectorAll('input, select');
        
        // Cek apakah ada data yang tersimpan sebelumnya, jika ada, isikan ke form
        formElements.forEach(element => {
            const savedValue = sessionStorage.getItem(element.name);
            if (savedValue !== null) {
                element.value = savedValue;
            }
        });

        // 2. Logika Form Submit & Tombol Loading
        form.addEventListener('submit', function(e) {
            const submitBtn = form.querySelector('button[type="submit"]');
            
            if (submitBtn.classList.contains('is-loading')) {
                e.preventDefault();
                return;
            }

            // --- Simpan semua inputan ke Session Storage saat tombol ditekan ---
            formElements.forEach(element => {
                sessionStorage.setItem(element.name, element.value);
            });

            // Efek Loading
            submitBtn.classList.add('is-loading');
            submitBtn.style.cursor = 'not-allowed';
            submitBtn.style.opacity = '0.9';
            submitBtn.innerHTML = '<span class="loader"></span> AI Sedang Menganalisis...';
        });
    }
});