/* =========================================
   1. DROPDOWN MENU LOGIC (Hamburger)
   ========================================= */

function toggleDropdown() {
    var menu = document.getElementById("dropdownMenu");
    if (menu.style.display === "block") {
        menu.style.display = "none";
    } else {
        menu.style.display = "block";
    }
}

// Close the dropdown if the user clicks outside of it
window.onclick = function (event) {
    // If user clicks anywhere that isn't the menu icon...
    if (!event.target.matches('.menu-icon')) {
        var dropdowns = document.getElementsByClassName("dropdown-content");
        for (var i = 0; i < dropdowns.length; i++) {
            var openDropdown = dropdowns[i];
            if (openDropdown.style.display === "block") {
                openDropdown.style.display = "none";
            }
        }
    }

    // Also close Modals if clicking outside them
    const callModal = document.getElementById("callUsModal");
    const aboutModal = document.getElementById("aboutUsModal");

    if (event.target == callModal) {
        callModal.style.display = "none";
        const audio = document.getElementById("callAudio");
        if (audio) { audio.pause(); audio.currentTime = 0; }
    }
    if (event.target == aboutModal) {
        aboutModal.style.display = "none";
    }
}


/* =========================================
   2. ADD TO CART LOGIC (Connected to Python)
   ========================================= */

function addToCart() {
    // A. Get Quantity
    const qtyInput = document.getElementById('qty');
    const qty = qtyInput ? parseInt(qtyInput.value) : 1;

    // B. Get Selected Size
    let size = "100"; // Default fallback
    const sizeRadios = document.getElementsByName('size');
    for (let radio of sizeRadios) {
        if (radio.checked) {
            size = radio.value;
            break;
        }
    }

    // C. Get Product Details from the HTML
    // We grab these directly from the visible elements on the page
    // Note: We use .product-title because that matches your new HTML templates
    const titleElement = document.querySelector('.product-title');
    const name = titleElement ? titleElement.innerText : "Unknown Product";

    // Price parsing: Remove "₱", commas, and whitespace
    const priceElement = document.getElementById('price');
    let price = 0;
    if (priceElement) {
        const priceText = priceElement.innerText;
        // Example: "₱1,445.00" -> "144500" -> 1445
        price = parseInt(priceText.replace(/[^0-9]/g, '')) / 100;
    }

    const imgElement = document.querySelector('.product-img');
    const image = imgElement ? imgElement.src : "";

    // D. Prepare data to send to Python
    const payload = {
        id: name, // Using name as ID for simplicity right now
        name: name,
        price: price,
        size: size,
        qty: qty,
        image: image
    };

    // E. Send to Flask Server
    console.log("Sending to cart:", payload); // Debugging line

    fetch('/add_to_cart', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify(payload),
    })
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                // Redirect to the new Cart Page
                window.location.href = "/cart";
            } else {
                alert("Something went wrong adding to cart.");
            }
        })
        .catch((error) => {
            console.error('Error:', error);
            alert("Error connecting to server.");
        });
}

/* --- SCROLL REVEAL SCRIPT --- */
window.addEventListener('scroll', reveal);

function reveal() {
    var reveals = document.querySelectorAll('.reveal');

    for (var i = 0; i < reveals.length; i++) {
        var windowheight = window.innerHeight;
        var revealtop = reveals[i].getBoundingClientRect().top;
        var revealpoint = 150; // Trigger point

        if (revealtop < windowheight - revealpoint) {
            reveals[i].classList.add('active');
        } else {
            reveals[i].classList.remove('active'); // Optional: remove this line if you want them to stay visible once revealed
        }
    }
}


/* =========================================
   3. MODAL LOGIC (Contact Us / About Us)
   ========================================= */

document.addEventListener('DOMContentLoaded', function () {
    // Get the modals
    var callModal = document.getElementById("callUsModal");
    var aboutModal = document.getElementById("aboutUsModal");

    // Get the buttons
    // Note: We use querySelector to be safe in case ID is missing or duplicated
    var callBtn = document.querySelector("a[href='#'][onclick*='callUsModal']");
    // Fallback if you used IDs in some places
    if (!callBtn) callBtn = document.getElementById("callUsBtn");

    var aboutBtn = document.querySelector("a[href='#'][onclick*='aboutUsModal']");
    if (!aboutBtn) aboutBtn = document.getElementById("aboutusBtn");

    // Get Close Spans
    var closeButtons = document.querySelectorAll(".close");

    // Close Button Logic
    closeButtons.forEach(btn => {
        btn.addEventListener('click', function () {
            if (aboutModal) aboutModal.style.display = "none";
            if (callModal) {
                callModal.style.display = "none";
                const audio = document.getElementById("callAudio");
                if (audio) { audio.pause(); audio.currentTime = 0; }
            }
        });
    });

    // We don't need to add "Open" event listeners here because 
    // your HTML uses inline onclick="document.getElementById...".
    // But if you wanted to clean up the HTML later, you would do it here.
});