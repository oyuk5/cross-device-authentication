export class ApiSender{
    constructor(endpoint){
        this.endpoint = endpoint;
    }

    async sendMovements(points,sessionId){
        try {
            const response = await fetch(this.endpoint, {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify({
                    session_id: sessionId,
                    timestamp: Date.now(),
                    points: points
                })
            })
            if (!response.ok) {
                throw new Error(`HTTP Error: ${response.status}`);
            }
            return true;
        }catch (error){
            return false;
        }
    }
}