const searchInput = document.getElementById("studentSearch");
const classFilter = document.getElementById("classFilter");
const genderFilter = document.getElementById("genderFilter");
const table = document.getElementById("studentsTable");
const studentCount = document.getElementById("studentCount");
const showingCount = document.getElementById("showingCount");

// Check if elements exist before running
if (searchInput && classFilter && genderFilter && table) {

    const rows = table.querySelectorAll("tbody tr");

    function filterStudents() {

        const search = searchInput.value.toLowerCase();
        const selectedClass = classFilter.value.toLowerCase();
        const selectedGender = genderFilter.value.toLowerCase();

        let visible = 0;

        rows.forEach(row => {

            const text = row.innerText.toLowerCase();

            const matchesSearch =
                text.includes(search);

            const matchesClass =
                !selectedClass ||
                text.includes(selectedClass);

            const matchesGender =
                !selectedGender ||
                text.includes(selectedGender);

            if (
                matchesSearch &&
                matchesClass &&
                matchesGender
            ) {

                row.style.display = "";
                visible++;

            } else {

                row.style.display = "none";

            }

        });

        if (studentCount) {
            studentCount.textContent = visible;
        }

        if (showingCount) {
            showingCount.textContent = visible;
        }
    }

    searchInput.addEventListener(
        "input",
        filterStudents
    );

    classFilter.addEventListener(
        "change",
        filterStudents
    );

    genderFilter.addEventListener(
        "change",
        filterStudents
    );

    // Initial student count
    if (studentCount) {
        studentCount.textContent = rows.length;
    }

    if (showingCount) {
        showingCount.textContent = rows.length;
    }
}


// Delete student
function deleteStudent() {

    const confirmDelete = confirm(
        "Are you sure you want to delete this student?"
    );

    if (confirmDelete) {

        alert(
            "Delete functionality will be connected to the database next."
        );

    }
}