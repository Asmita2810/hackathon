/**
 * MomFlow AI - Application Logic
 * Context-Aware Operating System for Working Moms
 * Features Pot-in-Pot 4-Container Architecture & Rescue Mode
 */

class MomFlowApp {
  constructor() {
    this.state = {
      workTasks: [
        { id: 'w1', title: 'Review Q3 Client Executive Summary', time: '30m', slot: '10:00 AM', priority: 'critical', done: false, deferred: false },
        { id: 'w2', title: 'Team Sync Meeting', time: '30m', slot: '11:30 AM', priority: 'important', done: false, deferred: false },
        { id: 'w3', title: 'Clear Inbox & Send 3 Client Updates', time: '20m', slot: '01:30 PM', priority: 'optional', done: false, deferred: false }
      ],
      babyTasks: [
        { id: 'b1', title: 'Morning Milk Feed & Carrot Purée', time: '30m', slot: '07:30 AM', priority: 'critical', done: true, deferred: false },
        { id: 'b2', title: 'Morning Sleep Window (Nap 1)', time: '75m', slot: '09:30 AM', priority: 'critical', done: true, deferred: false },
        { id: 'b3', title: 'Afternoon Milk Feed & Avocado Mash', time: '30m', slot: '12:30 PM', priority: 'critical', done: false, deferred: false },
        { id: 'b4', title: 'Afternoon Sleep Window (Nap 2)', time: '75m', slot: '02:30 PM', priority: 'critical', done: false, deferred: false }
      ],
      homeTasks: [
        { id: 'h1', title: 'Dual 1-Pot Rice Cooker Dinner Prep', time: '20m', slot: '05:00 PM', priority: 'important', done: false, deferred: false },
        { id: 'h2', title: 'Fold Laundry & Sterilize Bottles', time: '30m', slot: '06:00 PM', priority: 'optional', done: false, deferred: false }
      ],
      selfTasks: [
        { id: 's1', title: 'Morning Hydration Target (2 Glasses)', time: '5m', slot: '08:15 AM', priority: 'critical', done: true, deferred: false },
        { id: 's2', title: '10-Min Postpartum Micro-Rest Window', time: '10m', slot: '03:45 PM', priority: 'critical', done: false, deferred: false }
      ],
      rescueActive: false,
      lastRescueReason: ''
    };

    this.init();
  }

  init() {
    this.bindEvents();
    this.renderAllPots();
  }

  bindEvents() {
    // Rescue Trigger Button
    document.getElementById('triggerRescueBtn').addEventListener('click', () => {
      document.getElementById('rescueModal').classList.remove('hidden');
    });
  }

  closeRescueModal() {
    document.getElementById('rescueModal').classList.add('hidden');
  }

  confirmRescueMode() {
    const reason = document.getElementById('rescueReasonInput').value.trim() || 'Unexpected schedule interruption';
    this.executeRescueMode(reason);
    this.closeRescueModal();
    document.getElementById('rescueReasonInput').value = '';
  }

  executeRescueMode(reason) {
    this.state.rescueActive = true;
    this.state.lastRescueReason = reason;

    let savedMins = 0;
    let deferredCount = 0;
    let keptCount = 0;

    // Helper to defer tasks
    const processList = (list) => {
      list.forEach(t => {
        if (t.done) {
          keptCount++;
          return;
        }
        if (t.priority === 'optional') {
          t.deferred = true;
          savedMins += parseInt(t.time) || 20;
          deferredCount++;
        } else if (t.priority === 'important' && (reason.toLowerCase().includes('sick') || reason.toLowerCase().includes('exhausted'))) {
          t.deferred = true;
          savedMins += parseInt(t.time) || 20;
          deferredCount++;
        } else {
          t.deferred = false;
          keptCount++;
        }
      });
    };

    processList(this.state.workTasks);
    processList(this.state.homeTasks);
    processList(this.state.babyTasks);
    processList(this.state.selfTasks);

    this.renderAllPots();
    this.showRescueBanner(reason, savedMins, keptCount, deferredCount);
  }

  showRescueBanner(reason, savedMins, keptCount, deferredCount) {
    const banner = document.getElementById('rescueBanner');
    const content = document.getElementById('rescueBannerContent');
    banner.classList.remove('hidden');
    banner.scrollIntoView({ behavior: 'smooth' });

    content.innerHTML = `
      <div style="font-size: 14px;">
        <p><strong>Reason:</strong> "${reason}"</p>
        <p style="margin-top: 6px;"><strong>MomFlow AI Recalculation:</strong> Protected <strong>${keptCount}</strong> essential task(s) and deferred <strong>${deferredCount}</strong> optional task(s).</p>
        <div style="background: white; border-radius: 8px; padding: 12px; margin-top: 10px; border: 1px solid hsl(38, 70%, 80%); color: hsl(30, 80%, 30%); font-weight: 600;">
          💚 "The day changed. We are not trying to catch up. We freed up ${savedMins} minutes to protect the smallest, most useful version of today."
        </div>
      </div>
    `;

    document.getElementById('statTasksRescued').innerText = `${deferredCount} Deferred`;
  }

  dismissRescueBanner() {
    document.getElementById('rescueBanner').classList.add('hidden');
  }

  renderAllPots() {
    this.renderPot('workPotList', this.state.workTasks, 'work');
    this.renderPot('babyPotList', this.state.babyTasks, 'baby');
    this.renderPot('homePotList', this.state.homeTasks, 'home');
    this.renderPot('selfPotList', this.state.selfTasks, 'self');
  }

  renderPot(containerId, list, type) {
    const el = document.getElementById(containerId);
    if (!el) return;

    el.innerHTML = list.map(t => `
      <div class="pot-task-item ${t.done ? 'completed' : ''} ${t.deferred ? 'deferred' : ''}">
        <input type="checkbox" ${t.done ? 'checked' : ''} onchange="app.toggleTask('${type}', '${t.id}')">
        <span class="task-title-text">${t.title}</span>
        ${t.deferred ? '<span class="status-tag next">DEFERRED</span>' : `<span class="task-time">${t.time}</span>`}
      </div>
    `).join('');
  }

  toggleTask(type, id) {
    const map = { work: this.state.workTasks, baby: this.state.babyTasks, home: this.state.homeTasks, self: this.state.selfTasks };
    const list = map[type];
    if (list) {
      const task = list.find(t => t.id === id);
      if (task) {
        task.done = !task.done;
        this.renderAllPots();
      }
    }
  }

  addTask(type) {
    const inputId = type === 'work' ? 'newWorkInput' : type === 'baby' ? 'newBabyInput' : type === 'home' ? 'newHomeInput' : 'newSelfInput';
    const input = document.getElementById(inputId);
    const val = input.value.trim();
    if (!val) return;

    const map = { work: this.state.workTasks, baby: this.state.babyTasks, home: this.state.homeTasks, self: this.state.selfTasks };
    const list = map[type];
    if (list) {
      list.push({
        id: `${type}_${Date.now()}`,
        title: val,
        time: '15m',
        slot: 'Flexible',
        priority: 'important',
        done: false,
        deferred: false
      });
      input.value = '';
      this.renderAllPots();
    }
  }
}

const app = new MomFlowApp();
