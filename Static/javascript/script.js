console.log("StudentHub JavaScript is working!");

document.addEventListener("DOMContentLoaded", function () {

    const searchInput = document.getElementById("dashboardSearch");

    if (!searchInput) {
        console.error("Search bar not found!");
        return;
    }

    console.log("Search bar connected successfully!");

    searchInput.addEventListener("input", function () {

        const searchText = this.value.toLowerCase().trim();

        const sections = document.querySelectorAll(
            ".content-card, .stat-card"
        );

        sections.forEach(function (section) {

            const sectionText = section.textContent.toLowerCase();

            section.style.display =
                sectionText.includes(searchText) ? "" : "none";

        });

    });

});