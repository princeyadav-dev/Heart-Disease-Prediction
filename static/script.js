const form = document.getElementById("predictionForm");

form.addEventListener("submit", function(event){

    const age = document.querySelector("[name='Age']").value;
    const bp = document.querySelector("[name='RestingBP']").value;
    const chol = document.querySelector("[name='Cholesterol']").value;
    const hr = document.querySelector("[name='MaxHR']").value;
    const oldpeak = document.querySelector("[name='Oldpeak']").value;

    if(age < 1 || age > 120){

        alert("Please enter a valid age.");
        event.preventDefault();
        return;

    }

    if(bp <= 0){

        alert("Resting Blood Pressure must be greater than 0.");
        event.preventDefault();
        return;

    }

    if(chol <= 0){

        alert("Cholesterol must be greater than 0.");
        event.preventDefault();
        return;

    }

    if(hr <= 0){

        alert("Maximum Heart Rate must be greater than 0.");
        event.preventDefault();
        return;

    }

    if(oldpeak < -5 || oldpeak > 10){

        alert("Oldpeak value seems invalid.");
        event.preventDefault();
        return;

    }

});