import { ApiSender } from './api.js';

class KeyTracker {
    constructor(sender) {
        this.sender = sender;
        this.sendInterval = 5000;

        this.keyData = [];
        this.sessionId = "user_" + Math.random().toString(36).slice(2, 9);
        
        this.currentKey = null;
        this.handleKeyDown = this.handleKeyDown.bind(this);
        this.handleKeyUp = this.handleKeyUp.bind(this);
        this.processBatch = this.processBatch.bind(this);
    }

    /**
     * Record keystroke and timestamp
     */
    handleKeyDown(e) {
        if (this.currentKey) return;

        this.currentKey = {
            key: e.key,
            press_time: Date.now()
        };
    }

    /**
     * Record key release, complete keystroke
     */
    handleKeyUp(e) {
        if (!this.currentKey || this.currentKey.key !== e.key) return;
        
        this.currentKey.release_time = Date.now();
        this.keyData.push(this.currentKey);
        this.currentKey = null;
    }

    /**
     * Send accumulated data to backend using ApiSender
     */
    async processBatch() {
        if (this.keyData.length === 0) return;

        const dataToSend = [...this.keyData];
        this.keyData = [];

        const isSuccess = await this.sender.sendData(dataToSend, this.sessionId);

        if (!isSuccess) {
            this.keyData = [...dataToSend, ...this.keyData];
        }
    }

    /**
     * Start keystroke listener
     */
    start() {
        document.addEventListener('keydown', this.handleKeyDown);
        document.addEventListener('keyup', this.handleKeyUp);
        setInterval(this.processBatch, this.sendInterval);
    }
}

const backendApi = new ApiSender('/api/behavioral/keystrokes');
const tracker = new KeyTracker(backendApi);
tracker.start();
