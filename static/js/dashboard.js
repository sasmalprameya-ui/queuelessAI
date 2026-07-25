const appointmentTab = document.getElementById("appointmentTab");
const labTab = document.getElementById("labTab");

const appointments = document.getElementById("appointments");
const labtests = document.getElementById("labtests");

// Show Appointments
appointmentTab.addEventListener("click", function () {

    appointments.style.display = "block";
    labtests.style.display = "none";

    appointmentTab.classList.add("active");
    labTab.classList.remove("active");

});

// Show Lab Tests
labTab.addEventListener("click", function () {

    appointments.style.display = "none";
    labtests.style.display = "block";

    labTab.classList.add("active");
    appointmentTab.classList.remove("active");

});