function sayHello() {
    const namaInput = document.getElementById("nm").value;
    if (namaInput.trim() !== "") {
        alert("Halo, " + namaInput + "! Silakan klik Submit untuk melanjutkan.");
    } else {
        alert("Hello World! Silakan masukkan nama terlebih dahulu.");
    }
}