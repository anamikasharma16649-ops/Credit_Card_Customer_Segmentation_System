const form = document.getElementById("predictForm");

form.addEventListener("submit", async function (e) {

    e.preventDefault();

    const customer = {

        BALANCE: parseFloat(document.getElementById("BALANCE").value),
        BALANCE_FREQUENCY: parseFloat(document.getElementById("BALANCE_FREQUENCY").value),
        PURCHASES: parseFloat(document.getElementById("PURCHASES").value),
        ONEOFF_PURCHASES: parseFloat(document.getElementById("ONEOFF_PURCHASES").value),
        INSTALLMENTS_PURCHASES: parseFloat(document.getElementById("INSTALLMENTS_PURCHASES").value),
        CASH_ADVANCE: parseFloat(document.getElementById("CASH_ADVANCE").value),
        PURCHASES_FREQUENCY: parseFloat(document.getElementById("PURCHASES_FREQUENCY").value),
        ONEOFF_PURCHASES_FREQUENCY: parseFloat(document.getElementById("ONEOFF_PURCHASES_FREQUENCY").value),
        PURCHASES_INSTALLMENTS_FREQUENCY: parseFloat(document.getElementById("PURCHASES_INSTALLMENTS_FREQUENCY").value),
        CASH_ADVANCE_FREQUENCY: parseFloat(document.getElementById("CASH_ADVANCE_FREQUENCY").value),
        CASH_ADVANCE_TRX: parseInt(document.getElementById("CASH_ADVANCE_TRX").value),
        PURCHASES_TRX: parseInt(document.getElementById("PURCHASES_TRX").value),
        CREDIT_LIMIT: parseFloat(document.getElementById("CREDIT_LIMIT").value),
        PAYMENTS: parseFloat(document.getElementById("PAYMENTS").value),
        MINIMUM_PAYMENTS: parseFloat(document.getElementById("MINIMUM_PAYMENTS").value),
        PRC_FULL_PAYMENT: parseFloat(document.getElementById("PRC_FULL_PAYMENT").value),
        TENURE: parseInt(document.getElementById("TENURE").value)

    };

    document.getElementById("prediction").innerHTML = "Predicting...";

    try{

        const response = await fetch("http://127.0.0.1:8000/predict",{

            method:"POST",

            headers:{
                "Content-Type":"application/json"
            },

            body:JSON.stringify(customer)

        });

        const result = await response.json();

        document.getElementById("prediction").innerHTML =
        "Customer belongs to Cluster " + result.prediction;

    }

    catch(error){

        document.getElementById("prediction").innerHTML =
        "Unable to connect to API";

    }

});