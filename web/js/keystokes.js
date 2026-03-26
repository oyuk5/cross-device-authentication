const recordedKeys = [];

document.addEventListener('keydown', function(event){

    const data = {
        key: event.key,
        time: Date.now()
    };

    recordedKeys.push(data);
    console.log("Recorded:", data);
});