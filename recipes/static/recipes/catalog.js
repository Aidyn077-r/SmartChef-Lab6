document.addEventListener("DOMContentLoaded", () => {
    const form = document.querySelector("#catalog-form");
    if (!form) return;

    const search = document.querySelector("#product-search");
    const cards = [...document.querySelectorAll(".product-card")];
    const checks = [...document.querySelectorAll(
        'input[name="selected_products"]'
    )];

    const filters = document.querySelectorAll("[data-filter]");
    const tags = document.querySelector("#selected-tags");
    const count = document.querySelector("#selected-count");
    const clear = document.querySelector("#clear-selection");
    const extra = form.querySelector("textarea");
    const generate = form.querySelector('[value="generate"]');
    const empty = document.querySelector("#empty-search");

    let category = "all";

    function update() {
        const selected = checks.filter(c => c.checked);

        count.textContent = selected.length;
        tags.replaceChildren();

        selected.forEach(check => {
            const tag = document.createElement("button");
            tag.type = "button";
            tag.className = "tag";
            tag.textContent = check.dataset.name + " ×";

            tag.onclick = () => {
                check.checked = false;
                update();
            };

            tags.appendChild(tag);
        });

        generate.disabled =
            selected.length === 0 && !extra.value.trim();
    }

    function filterProducts() {
        const query = search.value.toLowerCase().trim();
        let visible = 0;

        cards.forEach(card => {
            const matchCategory =
                category === "all" ||
                card.dataset.category === category;

            const matchSearch =
                card.dataset.search.toLowerCase().includes(query);

            card.hidden = !(matchCategory && matchSearch);

            if (!card.hidden) visible++;
        });

        empty.hidden = visible !== 0;
    }

    filters.forEach(button => {
        button.onclick = () => {
            category = button.dataset.filter;

            filters.forEach(b =>
                b.classList.remove("active")
            );

            button.classList.add("active");
            filterProducts();
        };
    });

    checks.forEach(check =>
        check.addEventListener("change", update)
    );

    search.addEventListener("input", filterProducts);
    extra.addEventListener("input", update);

    clear.onclick = () => {
        checks.forEach(check => check.checked = false);
        extra.value = "";
        update();
    };

    form.querySelectorAll("[data-language]").forEach(button => {
        button.addEventListener("click", () => {
            const action = document.createElement("input");
            action.type = "hidden";
            action.name = "action";
            action.value = "language";
            form.appendChild(action);
        });
    });

    filters[0]?.classList.add("active");
    update();
    filterProducts();
    });