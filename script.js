const characterList = document.querySelector("#character-list");
const sortDescription = document.querySelector("#sort-description");
const sortButtons = document.querySelectorAll("[data-sort]");

const academyCharacters = [
    { nom: "Lira", tipus: "Arquera", nivell: 6, vida: 72 },
    { nom: "Thorin", tipus: "Guerrer", nivell: 8, vida: 115 },
    { nom: "Merlina", tipus: "Maga", nivell: 9, vida: 64 },
    { nom: "Brom", tipus: "Tanc", nivell: 5, vida: 140 },
    { nom: "Elda", tipus: "Sanadora", nivell: 7, vida: 88 }
];

const sortModes = {
    name: {
        label: "Ordenat com si el criteri fos el nom.",
        comparator: (a, b) => a.nom.localeCompare(b.nom, "ca")
    },
    level: {
        label: "Ordenat per nivell de més alt a més baix.",
        comparator: (a, b) => b.nivell - a.nivell || a.nom.localeCompare(b.nom, "ca")
    },
    life: {
        label: "Ordenat per vida de menys a més.",
        comparator: (a, b) => a.vida - b.vida || a.nom.localeCompare(b.nom, "ca")
    }
};

function renderCharacters(mode) {
    const selectedMode = sortModes[mode] || sortModes.name;
    const orderedCharacters = [...academyCharacters].sort(selectedMode.comparator);

    sortDescription.textContent = selectedMode.label;

    characterList.innerHTML = orderedCharacters
        .map((character, index) => `
            <article class="character-item">
                <div class="character-rank">${index + 1}</div>
                <div class="character-main">
                    <strong>${character.nom}</strong>
                    <span>${character.tipus}</span>
                </div>
                <div class="character-stats">
                    <div>Nivell: ${character.nivell}</div>
                    <div>Vida: ${character.vida}</div>
                </div>
            </article>
        `)
        .join("");
}

sortButtons.forEach(button => {
    button.addEventListener("click", () => {
        const mode = button.dataset.sort;

        sortButtons.forEach(item => item.classList.remove("is-active"));
        button.classList.add("is-active");

        renderCharacters(mode);
    });
});

renderCharacters("name");
