const form = document.getElementById("searchForm");

if (form) {
    form.addEventListener("submit", function(event) {
        event.preventDefault();

        const username = document
            .getElementById("username")
            .value.trim();

        if (username) {
            window.location.href =
                "/dashboard?user=" +
                encodeURIComponent(username);
        }
    });
}

async function loadDashboard() {
    const profile = document.getElementById("profile");

    if (!profile) return;

    const params = new URLSearchParams(
        window.location.search
    );

    const username = params.get("user");

    if (!username) {
        profile.textContent = "Please enter a username.";
        return;
    }

    profile.textContent = "Analyzing GitHub profile...";

    try {
        const response = await fetch(
            "/api/analyze/" + encodeURIComponent(username)
        );

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Analysis failed");
        }

        profile.textContent = "";

        const image = document.createElement("img");
        image.src = data.profile.avatar_url;
        image.alt = "GitHub profile picture";

        const name = document.createElement("h2");
        name.textContent = data.profile.name || data.profile.login;

        profile.append(image, name);

        document.getElementById("repos").textContent =
            data.analysis.total_repositories;

        document.getElementById("stars").textContent =
            data.analysis.total_stars;

        document.getElementById("forks").textContent =
            data.analysis.total_forks;

        document.getElementById("followers").textContent =
            data.profile.followers;

        showSkills("skills", data.skills);
        showSkills("recommendations", data.recommendations);

        drawChart(data.analysis.languages);

        await loadHistory();

    } catch (error) {
        profile.textContent = error.message;
    }
}

function showSkills(id, skills) {
    const container = document.getElementById(id);
    container.textContent = "";

    if (skills.length === 0) {
        container.textContent = "No matching skills found.";
        return;
    }

    skills.forEach(function(skill) {
        const element = document.createElement("span");
        element.className = "skill";
        element.textContent = skill;
        container.appendChild(element);
    });
}

function drawChart(languages) {
    const labels = Object.keys(languages);
    const values = Object.values(languages);

    if (labels.length === 0) return;

    new Chart(
        document.getElementById("languageChart"),
        {
            type: "doughnut",
            data: {
                labels: labels,
                datasets: [{
                    label: "Repositories",
                    data: values
                }]
            },
            options: {
                responsive: true,
                plugins: {
                    legend: {
                        labels: {
                            color: "#ffffff"
                        }
                    }
                }
            }
        }
    );
}

async function loadHistory() {
    const response = await fetch("/api/history");

    if (!response.ok) {
        throw new Error("Could not load history.");
    }

    const history = await response.json();
    const container = document.getElementById("history");
    container.textContent = "";

    history.forEach(function(item) {
        const line = document.createElement("p");

        line.textContent =
            item.username +
            " | Repositories: " +
            item.result.analysis.total_repositories +
            " | Stars: " +
            item.result.analysis.total_stars;

        container.appendChild(line);
    });
}

loadDashboard();