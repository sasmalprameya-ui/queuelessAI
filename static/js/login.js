const data = await response.json();

console.log(data);

document.getElementById("demoOtp").innerText =
    "Demo OTP: " + data.otp; 