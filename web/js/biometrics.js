    import { ApiSender } from './api.js';
    
    class MouseTracker {
        constructor(sender) {
            this.sender = sender;
            this.sendInterval = 5000;
            this.recordInterval = 50;
    
            this.mouseData = [];
            this.lastRecordTime = 0;
            this.sessionId = "user_" + Math.random().toString(36).slice(2, 9);
    
            this.handleMouseMove = this.handleMouseMove.bind(this);
            this.processBatch = this.processBatch.bind(this);
        }
    
        /**
         * Record mouse coordinates and timestamp
         */
        handleMouseMove(e) {
            const now = Date.now();
            if (now - this.lastRecordTime > this.recordInterval) {
                this.mouseData.push({
                    x: e.pageX,
                    y: e.pageY,
                    t: now
                });
                this.lastRecordTime = now;
            }
        };
    
        /**
         * Send accumulated data to backend using ApiSender
         */
        async processBatch() {
            if (this.mouseData.length === 0) return;
    
            const dataToSend = [...this.mouseData];
            this.mouseData = [];
    
            const isSuccess = await this.sender.sendData(dataToSend, this.sessionId);
    
            if (!isSuccess) {
                this.mouseData = [...dataToSend, ...this.mouseData];
            }
        }
    
        /**
         * Start mouse movement listener
         */
        start() {
            document.addEventListener('mousemove', this.handleMouseMove);
            setInterval(this.processBatch, this.sendInterval);
        }
    }
    
    const backendApi = new ApiSender('/api/behavioral/movements');
    const tracker = new MouseTracker(backendApi);
    tracker.start();
