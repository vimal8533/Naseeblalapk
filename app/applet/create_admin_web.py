import os

html_content = r'''<!DOCTYPE html>
<html lang="hi">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no, viewport-fit=cover">
  <title>Naseeb Lal Market — Admin Portal (iPhone & Web)</title>
  
  <!-- Apple iOS Web App Meta Tags -->
  <meta name="apple-mobile-web-app-capable" content="yes">
  <meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
  <meta name="apple-mobile-web-app-title" content="NLM Admin">
  <link rel="apple-touch-icon" href="/market_logo.png">
  <link rel="manifest" href="/manifest.json">
  <meta name="theme-color" content="#0A192F">
  
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
  
  <style>
    :root {
      --navy-dark: #0A192F;
      --navy-primary: #1E3A8A;
      --gold-primary: #D97706;
      --gold-dark: #B45309;
      --gold-light: #FEF3C7;
      --green-status: #059669;
      --green-bg: #ECFDF5;
      --red-status: #DC2626;
      --red-bg: #FEF2F2;
      --amber-status: #D97706;
      --amber-bg: #FFFBEB;
      --bg-page: #F1F5F9;
      --card-bg: #FFFFFF;
      --border-color: #E2E8F0;
      --text-main: #0F172A;
      --text-muted: #64748B;
    }
    
    * {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
      -webkit-tap-highlight-color: transparent;
    }
    
    body {
      font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
      background: var(--bg-page);
      color: var(--text-main);
      min-height: 100vh;
      padding-top: env(safe-area-inset-top, 0px);
      padding-bottom: calc(env(safe-area-inset-bottom, 0px) + 75px);
    }
    
    /* Top Navigation Bar */
    .top-nav {
      background: var(--navy-dark);
      color: #FFFFFF;
      padding: 12px 16px;
      position: sticky;
      top: 0;
      z-index: 100;
      display: flex;
      justify-content: space-between;
      align-items: center;
      box-shadow: 0 4px 14px rgba(10, 25, 47, 0.25);
      border-bottom: 3px solid var(--gold-primary);
    }
    
    .nav-brand {
      display: flex;
      align-items: center;
      gap: 10px;
    }
    
    .nav-logo {
      width: 38px;
      height: 38px;
      border-radius: 9px;
      background: #FFFFFF;
      padding: 2px;
      object-fit: contain;
    }
    
    .nav-title {
      font-size: 1rem;
      font-weight: 800;
      letter-spacing: -0.3px;
      color: #FFFFFF;
    }
    
    .nav-subtitle {
      font-size: 0.72rem;
      color: #FDE68A;
      font-weight: 600;
    }
    
    .nav-actions {
      display: flex;
      align-items: center;
      gap: 8px;
    }
    
    .btn-sync {
      background: rgba(255,255,255,0.12);
      border: 1px solid rgba(255,255,255,0.25);
      color: #FFFFFF;
      border-radius: 8px;
      padding: 6px 10px;
      font-size: 0.75rem;
      font-weight: 600;
      cursor: pointer;
      display: flex;
      align-items: center;
      gap: 5px;
    }
    
    .btn-sync.spinning #syncIcon {
      animation: spin 1s linear infinite;
    }
    
    @keyframes spin { 100% { transform: rotate(360deg); } }

    /* Main Container */
    .container {
      max-width: 768px;
      margin: 0 auto;
      padding: 16px 12px;
      display: flex;
      flex-direction: column;
      gap: 14px;
    }
    
    /* Month Selector & Workspace Strip */
    .controls-strip {
      background: var(--card-bg);
      border: 1px solid var(--border-color);
      border-radius: 14px;
      padding: 12px;
      display: flex;
      flex-direction: column;
      gap: 10px;
      box-shadow: 0 1px 3px rgba(0,0,0,0.04);
    }
    
    .selector-row {
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 10px;
    }
    
    .select-month {
      flex: 1;
      padding: 9px 12px;
      border-radius: 10px;
      border: 1.5px solid var(--border-color);
      font-family: inherit;
      font-size: 0.9rem;
      font-weight: 700;
      background: #F8FAFC;
      color: var(--navy-dark);
      outline: none;
    }
    
    .workspace-toggle {
      display: flex;
      background: #F1F5F9;
      border-radius: 10px;
      padding: 3px;
      gap: 2px;
    }
    
    .ws-btn {
      border: none;
      background: transparent;
      padding: 6px 12px;
      border-radius: 8px;
      font-size: 0.78rem;
      font-weight: 700;
      color: var(--text-muted);
      cursor: pointer;
      transition: all 0.2s;
    }
    
    .ws-btn.active {
      background: #FFFFFF;
      color: var(--navy-dark);
      box-shadow: 0 1px 3px rgba(0,0,0,0.1);
    }

    /* Financial Summary Cards */
    .metrics-grid {
      display: grid;
      grid-template-columns: repeat(2, 1fr);
      gap: 10px;
    }
    
    .metric-card {
      background: var(--card-bg);
      border: 1px solid var(--border-color);
      border-radius: 14px;
      padding: 12px 14px;
      display: flex;
      flex-direction: column;
      gap: 4px;
      box-shadow: 0 1px 3px rgba(0,0,0,0.04);
      position: relative;
      overflow: hidden;
    }
    
    .metric-card::before {
      content: '';
      position: absolute;
      left: 0;
      top: 0;
      bottom: 0;
      width: 4px;
    }
    
    .metric-card.green::before { background: var(--green-status); }
    .metric-card.red::before { background: var(--red-status); }
    .metric-card.navy::before { background: var(--navy-primary); }
    .metric-card.gold::before { background: var(--gold-primary); }
    
    .metric-label {
      font-size: 0.72rem;
      font-weight: 700;
      color: var(--text-muted);
      letter-spacing: 0.3px;
      text-transform: uppercase;
    }
    
    .metric-value {
      font-size: 1.35rem;
      font-weight: 800;
      color: var(--navy-dark);
      line-height: 1.2;
    }
    
    .metric-sub {
      font-size: 0.72rem;
      color: var(--text-muted);
      font-weight: 500;
    }

    /* Quick Action Buttons */
    .quick-actions {
      display: grid;
      grid-template-columns: repeat(2, 1fr);
      gap: 10px;
    }
    
    .btn-action {
      background: #FFFFFF;
      border: 1.5px solid var(--border-color);
      border-radius: 12px;
      padding: 11px 12px;
      display: flex;
      align-items: center;
      gap: 8px;
      cursor: pointer;
      font-family: inherit;
      font-weight: 700;
      font-size: 0.82rem;
      color: var(--navy-dark);
      box-shadow: 0 1px 3px rgba(0,0,0,0.04);
      transition: all 0.15s;
    }
    
    .btn-action:active {
      transform: scale(0.98);
      background: #F8FAFC;
    }
    
    .btn-action.gold-btn {
      background: var(--gold-light);
      border-color: #FDE68A;
      color: var(--gold-dark);
    }

    /* Search Bar */
    .search-box {
      position: relative;
    }
    
    .search-input {
      width: 100%;
      padding: 11px 14px 11px 36px;
      border-radius: 12px;
      border: 1.5px solid var(--border-color);
      background: var(--card-bg);
      font-family: inherit;
      font-size: 0.88rem;
      color: var(--text-main);
      outline: none;
    }
    
    .search-input:focus {
      border-color: var(--navy-primary);
    }
    
    .search-icon {
      position: absolute;
      left: 12px;
      top: 50%;
      transform: translateY(-50%);
      font-size: 0.95rem;
      color: var(--text-muted);
    }

    /* Tenant Cards List */
    .tenants-list {
      display: flex;
      flex-direction: column;
      gap: 12px;
    }
    
    .tenant-card {
      background: var(--card-bg);
      border: 1px solid var(--border-color);
      border-radius: 16px;
      padding: 14px;
      display: flex;
      flex-direction: column;
      gap: 10px;
      box-shadow: 0 1px 4px rgba(0,0,0,0.04);
    }
    
    .t-header {
      display: flex;
      justify-content: space-between;
      align-items: flex-start;
      gap: 10px;
    }
    
    .t-avatar-row {
      display: flex;
      align-items: center;
      gap: 10px;
      flex: 1;
    }
    
    .t-avatar {
      width: 42px;
      height: 42px;
      border-radius: 50%;
      background: var(--navy-dark);
      color: #FDE68A;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 1.1rem;
      font-weight: 800;
      flex-shrink: 0;
    }
    
    .t-avatar.flat {
      background: #0F766E;
      color: #FFFFFF;
    }
    
    .t-name-box {
      display: flex;
      flex-direction: column;
      overflow: hidden;
    }
    
    .t-business {
      font-size: 0.95rem;
      font-weight: 800;
      color: var(--navy-dark);
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }
    
    .t-person {
      font-size: 0.78rem;
      color: var(--text-muted);
      font-weight: 600;
    }
    
    .t-badge-status {
      padding: 4px 9px;
      border-radius: 8px;
      font-size: 0.72rem;
      font-weight: 800;
      text-transform: uppercase;
      letter-spacing: 0.4px;
    }
    
    .t-badge-status.paid {
      background: var(--green-bg);
      color: var(--green-status);
      border: 1px solid #A7F3D0;
    }
    
    .t-badge-status.partial {
      background: var(--amber-bg);
      color: var(--amber-status);
      border: 1px solid #FDE68A;
    }
    
    .t-badge-status.pending {
      background: var(--red-bg);
      color: var(--red-status);
      border: 1px solid #FECACA;
    }

    /* Due Details Strip */
    .due-breakdown {
      background: #F8FAFC;
      border: 1px solid #E2E8F0;
      border-radius: 10px;
      padding: 8px 10px;
      display: flex;
      justify-content: space-between;
      align-items: center;
    }
    
    .due-item {
      display: flex;
      flex-direction: column;
    }
    
    .due-item-lbl {
      font-size: 0.68rem;
      font-weight: 700;
      color: var(--text-muted);
      text-transform: uppercase;
    }
    
    .due-item-val {
      font-size: 0.92rem;
      font-weight: 800;
      color: var(--navy-dark);
    }
    
    .due-item-val.red {
      color: var(--red-status);
    }
    
    .due-item-val.green {
      color: var(--green-status);
    }

    /* Card Action Buttons */
    .t-actions-row {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 6px;
      margin-top: 2px;
    }
    
    .btn-t-action {
      border: 1px solid var(--border-color);
      border-radius: 8px;
      padding: 7px 4px;
      background: #FFFFFF;
      font-family: inherit;
      font-size: 0.72rem;
      font-weight: 700;
      cursor: pointer;
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 4px;
      color: var(--navy-dark);
      transition: all 0.15s;
    }
    
    .btn-t-action:active {
      transform: scale(0.97);
    }
    
    .btn-t-action.wa {
      background: #DCFCE7;
      border-color: #86EFAC;
      color: #15803D;
    }
    
    .btn-t-action.collect {
      background: var(--navy-dark);
      color: #FFFFFF;
      border-color: var(--navy-dark);
    }
    
    .btn-t-action.portal {
      background: #EFF6FF;
      border-color: #BFDBFE;
      color: var(--navy-primary);
    }

    /* Modal / Popups */
    .modal-backdrop {
      position: fixed;
      top: 0;
      left: 0;
      right: 0;
      bottom: 0;
      background: rgba(10, 25, 47, 0.6);
      backdrop-filter: blur(4px);
      z-index: 200;
      display: none;
      align-items: center;
      justify-content: center;
      padding: 16px;
    }
    
    .modal-card {
      background: #FFFFFF;
      width: 100%;
      max-width: 480px;
      border-radius: 20px;
      padding: 20px;
      box-shadow: 0 20px 40px rgba(0,0,0,0.2);
      display: flex;
      flex-direction: column;
      gap: 14px;
      max-height: 90vh;
      overflow-y: auto;
    }
    
    .modal-title {
      font-size: 1.1rem;
      font-weight: 800;
      color: var(--navy-dark);
      display: flex;
      align-items: center;
      justify-content: space-between;
    }
    
    .form-group {
      display: flex;
      flex-direction: column;
      gap: 6px;
    }
    
    .form-label {
      font-size: 0.78rem;
      font-weight: 700;
      color: var(--text-muted);
    }
    
    .form-input {
      padding: 10px 12px;
      border-radius: 10px;
      border: 1.5px solid var(--border-color);
      font-family: inherit;
      font-size: 0.9rem;
      outline: none;
    }
    
    .form-input:focus {
      border-color: var(--navy-primary);
    }
    
    .btn-primary {
      background: var(--navy-dark);
      color: #FFFFFF;
      border: none;
      border-radius: 10px;
      padding: 12px;
      font-family: inherit;
      font-size: 0.95rem;
      font-weight: 800;
      cursor: pointer;
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 8px;
    }
    
    .btn-primary.gold {
      background: var(--gold-primary);
      color: #FFFFFF;
    }

    /* Bottom iOS-Friendly Navigation */
    .bottom-bar {
      position: fixed;
      bottom: 0;
      left: 0;
      right: 0;
      background: #FFFFFF;
      border-top: 1px solid var(--border-color);
      display: flex;
      justify-content: space-around;
      padding: 8px 12px calc(env(safe-area-inset-bottom, 0px) + 8px);
      z-index: 100;
      box-shadow: 0 -4px 14px rgba(0,0,0,0.05);
    }
    
    .bottom-tab {
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 3px;
      border: none;
      background: transparent;
      color: var(--text-muted);
      font-family: inherit;
      font-size: 0.72rem;
      font-weight: 700;
      cursor: pointer;
    }
    
    .bottom-tab.active {
      color: var(--navy-dark);
    }
    
    .bottom-tab-icon {
      font-size: 1.25rem;
    }

    /* iOS Add to Home Banner */
    .ios-banner {
      background: #EFF6FF;
      border: 1px solid #BFDBFE;
      border-radius: 12px;
      padding: 10px 14px;
      display: flex;
      align-items: center;
      gap: 10px;
      font-size: 0.78rem;
      color: #1E3A8A;
      line-height: 1.4;
    }
    
    .toast {
      position: fixed;
      bottom: 85px;
      left: 50%;
      transform: translateX(-50%);
      background: rgba(10, 25, 47, 0.95);
      color: #FFFFFF;
      padding: 10px 18px;
      border-radius: 30px;
      font-size: 0.82rem;
      font-weight: 700;
      z-index: 300;
      display: none;
      box-shadow: 0 4px 14px rgba(0,0,0,0.2);
    }
  </style>
</head>
<body>

  <!-- Top Sticky Navigation Bar -->
  <header class="top-nav">
    <div class="nav-brand">
      <img src="/market_logo.png" alt="Logo" class="nav-logo" onerror="this.style.display='none'">
      <div>
        <div class="nav-title">Naseeb Lal Market</div>
        <div class="nav-subtitle">Commercial ERP • iPhone & Web</div>
      </div>
    </div>
    <div class="nav-actions">
      <button class="btn-sync" id="syncBtn" onclick="refreshData()">
        <span id="syncIcon">🔄</span> Sync
      </button>
    </div>
  </header>

  <!-- Main Container -->
  <main class="container">

    <!-- iOS Add to Home Screen Prompt (Helpful on iPhone) -->
    <div class="ios-banner" id="iosPrompt" style="display:none;">
      <span style="font-size: 1.3rem;">📲</span>
      <div>
        <strong>iPhone me App jaisa chalayein:</strong> Safari me neeche <strong>Share ⬆️</strong> button dabakar <strong>"Add to Home Screen"</strong> par click karein!
      </div>
      <button style="border:none; background:transparent; font-size:1.1rem; cursor:pointer;" onclick="document.getElementById('iosPrompt').style.display='none'">✕</button>
    </div>

    <!-- Month & Workspace Strip -->
    <div class="controls-strip">
      <div class="selector-row">
        <label for="monthSelect" style="font-size:0.75rem; font-weight:700; color:var(--text-muted);">MONTH:</label>
        <select id="monthSelect" class="select-month" onchange="onMonthYearChange()">
          <option value="January_2026">January 2026</option>
          <option value="February_2026">February 2026</option>
          <option value="March_2026">March 2026</option>
          <option value="April_2026">April 2026</option>
          <option value="May_2026">May 2026</option>
          <option value="June_2026">June 2026</option>
          <option value="July_2026">July 2026</option>
          <option value="August_2026">August 2026</option>
          <option value="September_2026">September 2026</option>
          <option value="October_2026" selected>October 2026 (Active)</option>
          <option value="November_2026">November 2026</option>
          <option value="December_2026">December 2026</option>
        </select>
      </div>
      
      <div class="workspace-toggle">
        <button class="ws-btn active" id="wsAll" onclick="setWorkspace('ALL')">All Units</button>
        <button class="ws-btn" id="wsMarket" onclick="setWorkspace('MARKET')">Shops (Market)</button>
        <button class="ws-btn" id="wsPersonal" onclick="setWorkspace('PERSONAL')">Flats (Personal)</button>
      </div>
    </div>

    <!-- Financial Summary Cards -->
    <div class="metrics-grid">
      <div class="metric-card green">
        <div class="metric-label">Total Collected</div>
        <div class="metric-value" id="statCollected">₹0</div>
        <div class="metric-sub" id="statPaidCount">0 Tenants Paid</div>
      </div>
      <div class="metric-card red">
        <div class="metric-label">Remaining Dues</div>
        <div class="metric-value" id="statDues">₹0</div>
        <div class="metric-sub" id="statPendingCount">0 Pending</div>
      </div>
      <div class="metric-card navy">
        <div class="metric-label">Active Tenants</div>
        <div class="metric-value" id="statTenants">0</div>
        <div class="metric-sub">Commercial & Flats</div>
      </div>
      <div class="metric-card gold">
        <div class="metric-label">Total Units</div>
        <div class="metric-value" id="statShops">0</div>
        <div class="metric-sub" id="statOccupancy">0% Occupied</div>
      </div>
    </div>

    <!-- Quick Action Buttons -->
    <div class="quick-actions">
      <button class="btn-action gold-btn" onclick="openBatchMeterModal()">
        <span>⚡</span> Batch Meter Entry
      </button>
      <button class="btn-action" onclick="openAddTenantModal()">
        <span>➕</span> Naya Tenant Jodein
      </button>
    </div>

    <!-- Search Input -->
    <div class="search-box">
      <span class="search-icon">🔍</span>
      <input type="text" id="searchInput" class="search-input" placeholder="Dukan no. ya Kirayedaar ka naam khojein..." oninput="renderTenants()">
    </div>

    <!-- Tenants Ledger Cards List -->
    <div class="tenants-list" id="tenantsContainer">
      <div style="text-align:center; padding:30px; color:var(--text-muted); font-size:0.9rem;">
        Data load ho raha hai...
      </div>
    </div>

  </main>

  <!-- Bottom Navigation Bar for iOS & Web -->
  <nav class="bottom-bar">
    <button class="bottom-tab active" onclick="window.scrollTo({top:0, behavior:'smooth'})">
      <span class="bottom-tab-icon">📊</span>
      <span>Dashboard</span>
    </button>
    <button class="bottom-tab" onclick="openAddTenantModal()">
      <span class="bottom-tab-icon">➕</span>
      <span>Add Tenant</span>
    </button>
    <button class="bottom-tab" onclick="openBatchMeterModal()">
      <span class="bottom-tab-icon">⚡</span>
      <span>Electricity</span>
    </button>
    <a href="/index.html" class="bottom-tab" style="text-decoration:none;">
      <span class="bottom-tab-icon">🌐</span>
      <span>Portal</span>
    </a>
    <a href="/Naseeb_Lal_Market_Complete_Documentation.pdf" download class="bottom-tab" style="text-decoration:none;">
      <span class="bottom-tab-icon">📄</span>
      <span>PDF Doc</span>
    </a>
  </nav>

  <!-- Modal: Collect Rent (Full or Partial) -->
  <div class="modal-backdrop" id="collectModal">
    <div class="modal-card">
      <div class="modal-title">
        <span id="colTitle">Kiraya Jama Karein</span>
        <button style="border:none; background:transparent; font-size:1.2rem; cursor:pointer;" onclick="closeModal('collectModal')">✕</button>
      </div>
      
      <div style="background:#F8FAFC; padding:10px; border-radius:10px; font-size:0.82rem; color:var(--navy-dark); line-height:1.4;" id="colDueInfo">
        Kul Baaki: ₹0
      </div>

      <div class="form-group">
        <label class="form-label">Jama Kiye Gaye Rupaye (Amount Paid):</label>
        <input type="number" id="colAmount" class="form-input" placeholder="e.g. 5000">
      </div>

      <div class="form-group">
        <label class="form-label">Payment Mode:</label>
        <select id="colMode" class="form-input">
          <option value="CASH">Cash (Nakad)</option>
          <option value="UPI">UPI / PhonePe / GPay</option>
          <option value="BANK_TRANSFER">Bank Transfer / NEFT</option>
          <option value="CHEQUE">Cheque</option>
        </select>
      </div>

      <div class="form-group">
        <label class="form-label">Receipt / Transaction Reference (Optional):</label>
        <input type="text" id="colRef" class="form-input" placeholder="e.g. UTR-12938491823">
      </div>

      <button class="btn-primary" onclick="submitRentPayment()">
        <span>✓</span> Payment Save Karein & Sync
      </button>
    </div>
  </div>

  <!-- Modal: Batch Electricity Meter Readings -->
  <div class="modal-backdrop" id="meterModal">
    <div class="modal-card">
      <div class="modal-title">
        <span>⚡ Batch Electricity Readings</span>
        <button style="border:none; background:transparent; font-size:1.2rem; cursor:pointer;" onclick="closeModal('meterModal')">✕</button>
      </div>
      
      <div style="font-size:0.78rem; color:var(--text-muted);">
        Har dukan ka current meter reading daalein (Rate: ₹10/unit).
      </div>

      <div id="meterList" style="display:flex; flex-direction:column; gap:10px; max-height:55vh; overflow-y:auto;">
        <!-- Filled by JS -->
      </div>

      <button class="btn-primary gold" onclick="submitBatchMeters()">
        <span>⚡</span> Sabhi Readings Save Karein
      </button>
    </div>
  </div>

  <!-- Modal: Add New Tenant -->
  <div class="modal-backdrop" id="addTenantModal">
    <div class="modal-card">
      <div class="modal-title">
        <span>➕ Naya Kirayedaar Jodein</span>
        <button style="border:none; background:transparent; font-size:1.2rem; cursor:pointer;" onclick="closeModal('addTenantModal')">✕</button>
      </div>

      <div class="form-group">
        <label class="form-label">Kirayedaar Ka Naam (Legal Name):</label>
        <input type="text" id="addName" class="form-input" placeholder="e.g. Rajesh Kumar">
      </div>

      <div class="form-group">
        <label class="form-label">Dukan / Board Name (Business Trade):</label>
        <input type="text" id="addBusiness" class="form-input" placeholder="e.g. Kumar Garments">
      </div>

      <div class="form-group">
        <label class="form-label">Mobile Number (WhatsApp):</label>
        <input type="tel" id="addPhone" class="form-input" placeholder="e.g. 9876543210">
      </div>

      <div class="form-group">
        <label class="form-label">Assigned Shop / Flat No:</label>
        <input type="text" id="addShopNum" class="form-input" placeholder="e.g. Shop 12 ya Flat 201">
      </div>

      <div style="display:grid; grid-template-columns: 1fr 1fr; gap:10px;">
        <div class="form-group">
          <label class="form-label">Monthly Rent (₹):</label>
          <input type="number" id="addRent" class="form-input" placeholder="e.g. 8000">
        </div>
        <div class="form-group">
          <label class="form-label">Advance Deposit (₹):</label>
          <input type="number" id="addDeposit" class="form-input" placeholder="e.g. 20000">
        </div>
      </div>

      <div style="display:grid; grid-template-columns: 1fr 1fr; gap:10px;">
        <div class="form-group">
          <label class="form-label">Type:</label>
          <select id="addType" class="form-input">
            <option value="MARKET">Commercial Shop</option>
            <option value="PERSONAL">Residential Flat</option>
          </select>
        </div>
        <div class="form-group">
          <label class="form-label">Increment % / Year:</label>
          <input type="number" id="addInc" class="form-input" value="5" placeholder="5">
        </div>
      </div>

      <button class="btn-primary" onclick="submitAddTenant()">
        <span>✓</span> Tenant Save Karein & Cloud Sync
      </button>
    </div>
  </div>

  <!-- Toast Notification -->
  <div id="toast" class="toast">Safal raha!</div>

  <!-- Script for Real-Time Firebase Sync & Operations -->
  <script>
    const FIREBASE_BASE = "https://nasseblalmarkt-default-rtdb.firebaseio.com";
    
    let allShops = [];
    let allTenants = [];
    let allRents = {};
    let allEchoRecords = {};
    let currentWorkspace = 'ALL';
    let selectedRentForCollection = null;

    // Detect iPhone / iOS
    const isIOS = /iPad|iPhone|iPod/.test(navigator.userAgent) && !window.MSStream;
    const isStandalone = window.navigator.standalone || window.matchMedia('(display-mode: standalone)').matches;
    if (isIOS && !isStandalone) {
      document.getElementById('iosPrompt').style.display = 'flex';
    }

    function showToast(msg) {
      const t = document.getElementById('toast');
      t.innerText = msg;
      t.style.display = 'block';
      setTimeout(() => { t.style.display = 'none'; }, 3200);
    }

    function formatCurrency(val) {
      const num = Number(val) || 0;
      return '₹' + Math.round(num).toLocaleString('en-IN');
    }

    function setWorkspace(ws) {
      currentWorkspace = ws;
      document.getElementById('wsAll').classList.toggle('active', ws === 'ALL');
      document.getElementById('wsMarket').classList.toggle('active', ws === 'MARKET');
      document.getElementById('wsPersonal').classList.toggle('active', ws === 'PERSONAL');
      renderTenants();
    }

    function closeModal(id) {
      document.getElementById(id).style.display = 'none';
    }

    async function refreshData() {
      const syncBtn = document.getElementById('syncBtn');
      syncBtn.classList.add('spinning');
      try {
        const [shopsRes, tenantsRes, rentsRes, echoRes] = await Promise.all([
          fetch(`${FIREBASE_BASE}/shops.json`).then(r => r.json()).catch(() => ({})),
          fetch(`${FIREBASE_BASE}/tenants.json`).then(r => r.json()).catch(() => ({})),
          fetch(`${FIREBASE_BASE}/rents.json`).then(r => r.json()).catch(() => ({})),
          fetch(`${FIREBASE_BASE}/tenant_echo.json`).then(r => r.json()).catch(() => ({}))
        ]);

        // Parse shops
        allShops = shopsRes ? Object.values(shopsRes) : [];
        // Parse tenants (filter out deleted)
        allTenants = tenantsRes ? Object.values(tenantsRes).filter(t => !t.isDeleted) : [];
        allRents = rentsRes || {};
        allEchoRecords = echoRes || {};

        updateMetrics();
        renderTenants();
        showToast('Data Synced Live! ✓');
      } catch (err) {
        console.error(err);
        showToast('Sync Error: Network issue');
      } finally {
        syncBtn.classList.remove('spinning');
      }
    }

    function getSelectedMonthYear() {
      const val = document.getElementById('monthSelect').value;
      const parts = val.split('_');
      return { month: parts[0], year: parseInt(parts[1]) };
    }

    function onMonthYearChange() {
      updateMetrics();
      renderTenants();
    }

    function getRentForTenant(tenant, month, year) {
      const rentList = Object.values(allRents);
      let match = rentList.find(r => r.tenantId === tenant.id && r.month === month && r.year === year);
      
      if (!match) {
        // Fallback default structure
        const elec = tenant.electricityBill || 0;
        const total = (tenant.monthlyRent || 0) + elec + (tenant.previousDues || 0);
        match = {
          id: `rent_${tenant.id}_${month}_${year}`,
          tenantId: tenant.id,
          tenantName: tenant.name,
          shopNumber: tenant.shopNumber,
          month: month,
          year: year,
          amountDue: total,
          amountPaid: 0,
          pendingAmount: total,
          status: 'PENDING',
          isPartial: false,
          electricityBill: elec,
          pmcTax: 0,
          priorArrears: tenant.previousDues || 0,
          isPersonal: tenant.isPersonal || tenant.isFlat || false
        };
      }
      return match;
    }

    function updateMetrics() {
      const { month, year } = getSelectedMonthYear();
      let totalCollected = 0;
      let totalDues = 0;
      let paidCount = 0;
      let pendingCount = 0;

      allTenants.forEach(t => {
        const r = getRentForTenant(t, month, year);
        totalCollected += (r.amountPaid || 0);
        totalDues += (r.pendingAmount || 0);
        if (r.status === 'PAID') paidCount++;
        else pendingCount++;
      });

      document.getElementById('statCollected').innerText = formatCurrency(totalCollected);
      document.getElementById('statDues').innerText = formatCurrency(totalDues);
      document.getElementById('statPaidCount').innerText = `${paidCount} Tenants Paid`;
      document.getElementById('statPendingCount').innerText = `${pendingCount} Remaining Dues`;
      document.getElementById('statTenants').innerText = allTenants.length;
      document.getElementById('statShops').innerText = allShops.length || allTenants.length;
      
      const occPct = allShops.length > 0 ? Math.round((allTenants.length / allShops.length) * 100) : 100;
      document.getElementById('statOccupancy').innerText = `${occPct}% Occupied`;
    }

    function renderTenants() {
      const { month, year } = getSelectedMonthYear();
      const query = (document.getElementById('searchInput').value || '').toLowerCase().trim();
      const container = document.getElementById('tenantsContainer');

      let filtered = allTenants.filter(t => {
        if (currentWorkspace === 'MARKET' && (t.isPersonal || t.isFlat)) return false;
        if (currentWorkspace === 'PERSONAL' && !(t.isPersonal || t.isFlat)) return false;
        if (query) {
          const matchName = (t.name || '').toLowerCase().includes(query);
          const matchBiz = (t.businessName || '').toLowerCase().includes(query);
          const matchShop = (t.shopNumber || '').toLowerCase().includes(query);
          const matchPhone = (t.phone || '').includes(query);
          return matchName || matchBiz || matchShop || matchPhone;
        }
        return true;
      });

      if (filtered.length === 0) {
        container.innerHTML = `<div style="text-align:center; padding:30px; color:var(--text-muted); font-size:0.9rem;">Koi tenant nahi mila.</div>`;
        return;
      }

      container.innerHTML = filtered.map(t => {
        const r = getRentForTenant(t, month, year);
        const isFlat = t.isPersonal || t.isFlat;
        const mainTitle = t.businessName || t.name;
        const initial = mainTitle.charAt(0).toUpperCase();

        const statusClass = r.status === 'PAID' ? 'paid' : (r.isPartial ? 'partial' : 'pending');
        const statusText = r.status === 'PAID' ? 'PAID ✓' : (r.isPartial ? 'PARTIAL' : 'PENDING');

        const portalUrl = `https://naseeblalmarket.web.app/portal?echo=${t.id}_${month}_${year}`;

        return `
          <div class="tenant-card">
            <div class="t-header">
              <div class="t-avatar-row">
                <div class="t-avatar ${isFlat ? 'flat' : ''}">${initial}</div>
                <div class="t-name-box">
                  <div class="t-business">${mainTitle}</div>
                  <div class="t-person">${t.name} • ${t.shopNumber} ${t.phone ? '• ' + t.phone : ''}</div>
                </div>
              </div>
              <span class="t-badge-status ${statusClass}">${statusText}</span>
            </div>

            <!-- Due Breakdown Strip -->
            <div class="due-breakdown">
              <div class="due-item">
                <span class="due-item-lbl">Kul Bill</span>
                <span class="due-item-val">${formatCurrency(r.amountDue)}</span>
              </div>
              <div class="due-item">
                <span class="due-item-lbl">Jama Raashi</span>
                <span class="due-item-val green">${formatCurrency(r.amountPaid)}</span>
              </div>
              <div class="due-item">
                <span class="due-item-lbl">Baaki Dues</span>
                <span class="due-item-val red">${formatCurrency(r.pendingAmount)}</span>
              </div>
            </div>

            <!-- Action Buttons for iPhone -->
            <div class="t-actions-row">
              <button class="btn-t-action collect" onclick="openCollectModal('${t.id}')">
                <span>💰</span> Collect
              </button>
              <button class="btn-t-action wa" onclick="sendWhatsAppReminder('${t.id}')">
                <span>💬</span> WhatsApp
              </button>
              <a href="${portalUrl}" target="_blank" class="btn-t-action portal" style="text-decoration:none;">
                <span>🌐</span> Portal
              </a>
            </div>
          </div>
        `;
      }).join('');
    }

    function openCollectModal(tenantId) {
      const { month, year } = getSelectedMonthYear();
      const tenant = allTenants.find(t => t.id === tenantId);
      if (!tenant) return;

      const rent = getRentForTenant(tenant, month, year);
      selectedRentForCollection = rent;

      document.getElementById('colTitle').innerText = `Kiraya Jama: ${tenant.name}`;
      document.getElementById('colDueInfo').innerHTML = `
        <strong>${tenant.businessName || tenant.name} (${tenant.shopNumber})</strong><br>
        Month: ${month} ${year} | Kul Bill: ${formatCurrency(rent.amountDue)} | Baaki: <strong>${formatCurrency(rent.pendingAmount)}</strong>
      `;
      document.getElementById('colAmount').value = rent.pendingAmount > 0 ? rent.pendingAmount : rent.amountDue;
      document.getElementById('collectModal').style.display = 'flex';
    }

    async function submitRentPayment() {
      if (!selectedRentForCollection) return;
      const amount = parseFloat(document.getElementById('colAmount').value) || 0;
      const mode = document.getElementById('colMode').value;
      const ref = document.getElementById('colRef').value.trim();

      if (amount <= 0) {
        alert('Kripya valid amount daalein.');
        return;
      }

      const totalPaid = (selectedRentForCollection.amountPaid || 0) + amount;
      const pending = Math.max(0, selectedRentForCollection.amountDue - totalPaid);
      const isPaid = pending <= 0;

      const updatedRent = {
        ...selectedRentForCollection,
        amountPaid: totalPaid,
        pendingAmount: pending,
        status: isPaid ? 'PAID' : 'PARTIAL',
        isPartial: !isPaid && totalPaid > 0,
        paymentMode: mode,
        paymentDate: new Date().toLocaleDateString('en-GB'),
        transactionReference: ref,
        receiptNumber: selectedRentForCollection.receiptNumber || `NLM-${selectedRentForCollection.year}-${Math.floor(100 + Math.random() * 900)}`
      };

      try {
        const key = selectedRentForCollection.id;
        await fetch(`${FIREBASE_BASE}/rents/${key}.json`, {
          method: 'PUT',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify(updatedRent)
        });

        // Also log activity
        const logId = 'log_' + Date.now();
        await fetch(`${FIREBASE_BASE}/activity_logs/${logId}.json`, {
          method: 'PUT',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({
            id: logId,
            timestamp: Date.now(),
            action: 'COLLECT_RENT',
            details: `Collected ${formatCurrency(amount)} for ${selectedRentForCollection.tenantName} (${selectedRentForCollection.shopNumber}) - Mode: ${mode}`,
            performedBy: 'Vimal Kumar (Web Admin)',
            userRole: 'ADMIN'
          })
        });

        allRents[key] = updatedRent;
        closeModal('collectModal');
        updateMetrics();
        renderTenants();
        showToast('Payment Safalta-purvak Jama Ho Gaya! ✓');
      } catch (err) {
        console.error(err);
        alert('Payment save karne me error aaya: ' + err.message);
      }
    }

    function sendWhatsAppReminder(tenantId) {
      const { month, year } = getSelectedMonthYear();
      const tenant = allTenants.find(t => t.id === tenantId);
      if (!tenant) return;

      const rent = getRentForTenant(tenant, month, year);
      const portalUrl = `https://naseeblalmarket.web.app/portal?echo=${tenant.id}_${month}_${year}`;

      let msg = `*Namaskar ${tenant.name} ji,*\n`;
      msg += `Naseeb Lal Market (${tenant.shopNumber}) ka mahina *${month} ${year}* ka hisaab:\n\n`;
      msg += `• Kul Bill: ${formatCurrency(rent.amountDue)}\n`;
      if (rent.amountPaid > 0) {
        msg += `• Jama Ho Chuka: ${formatCurrency(rent.amountPaid)}\n`;
      }
      msg += `• *Baaki Dues: ${formatCurrency(rent.pendingAmount)}*\n`;
      if (rent.electricityBill > 0) {
        msg += `• Bijli Bill: ${formatCurrency(rent.electricityBill)}\n`;
      }
      msg += `\nAap apna online bill yaha dekh sakte hain:\n${portalUrl}\n\n`;
      msg += `Kripya baaki raashi samay par jama karayein.\nDhanyawaad,\n*Naseeb Lal Market (Vimal Kumar - 7654138539)*`;

      const cleanPhone = (tenant.phone || '').replace(/[^0-9]/g, '');
      const fullPhone = cleanPhone.length === 10 ? '91' + cleanPhone : cleanPhone;

      const waUrl = `https://api.whatsapp.com/send?phone=${fullPhone}&text=${encodeURIComponent(msg)}`;
      window.open(waUrl, '_blank');
    }

    function openBatchMeterModal() {
      const list = document.getElementById('meterList');
      list.innerHTML = allTenants.map(t => `
        <div style="background:#F8FAFC; border:1px solid #E2E8F0; padding:10px; border-radius:10px; display:flex; justify-content:space-between; align-items:center;">
          <div>
            <div style="font-weight:700; font-size:0.85rem;">${t.shopNumber} • ${t.businessName || t.name}</div>
            <div style="font-size:0.72rem; color:var(--text-muted);">Pichla Reading: ${t.lastMeterReading || 0} units</div>
          </div>
          <input type="number" class="form-input meter-input" data-tenant-id="${t.id}" data-prev="${t.lastMeterReading || 0}" style="width:100px; padding:6px 8px; font-weight:700;" placeholder="Reading">
        </div>
      `).join('');
      document.getElementById('meterModal').style.display = 'flex';
    }

    async function submitBatchMeters() {
      const inputs = document.querySelectorAll('.meter-input');
      const { month, year } = getSelectedMonthYear();
      let updatedCount = 0;

      for (let input of inputs) {
        const val = parseFloat(input.value);
        if (!isNaN(val) && val > 0) {
          const tenantId = input.getAttribute('data-tenant-id');
          const prev = parseFloat(input.getAttribute('data-prev')) || 0;
          const tenant = allTenants.find(t => t.id === tenantId);
          if (tenant) {
            const units = Math.max(0, val - prev);
            const elecBill = units * 10; // ₹10 per unit

            // Update rent record
            const rent = getRentForTenant(tenant, month, year);
            const newTotal = (tenant.monthlyRent || 0) + elecBill + (rent.priorArrears || 0);
            const pending = Math.max(0, newTotal - (rent.amountPaid || 0));

            const updatedRent = {
              ...rent,
              electricityUnits: units,
              electricityRate: 10,
              electricityBill: elecBill,
              previousReading: prev,
              currentReading: val,
              amountDue: newTotal,
              pendingAmount: pending
            };

            await fetch(`${FIREBASE_BASE}/rents/${rent.id}.json`, {
              method: 'PUT',
              headers: { 'Content-Type': 'application/json' },
              body: JSON.stringify(updatedRent)
            });

            // Update tenant's lastMeterReading
            await fetch(`${FIREBASE_BASE}/tenants/${tenant.id}/lastMeterReading.json`, {
              method: 'PUT',
              body: JSON.stringify(val)
            });

            allRents[rent.id] = updatedRent;
            tenant.lastMeterReading = val;
            updatedCount++;
          }
        }
      }

      closeModal('meterModal');
      updateMetrics();
      renderTenants();
      showToast(`${updatedCount} Dukano ka Meter Reading Save Hua! ⚡`);
    }

    function openAddTenantModal() {
      document.getElementById('addTenantModal').style.display = 'flex';
    }

    async function submitAddTenant() {
      const name = document.getElementById('addName').value.trim();
      const business = document.getElementById('addBusiness').value.trim();
      const phone = document.getElementById('addPhone').value.trim();
      const shopNum = document.getElementById('addShopNum').value.trim();
      const rent = parseFloat(document.getElementById('addRent').value) || 0;
      const deposit = parseFloat(document.getElementById('addDeposit').value) || 0;
      const type = document.getElementById('addType').value;
      const inc = parseFloat(document.getElementById('addInc').value) || 5;

      if (!name || !shopNum || rent <= 0) {
        alert('Kripya Naam, Shop Number aur Monthly Rent bharein.');
        return;
      }

      const newId = 'tenant_' + Date.now();
      const newTenant = {
        id: newId,
        name: name,
        businessName: business,
        phone: phone,
        shopNumber: shopNum,
        shopCount: 1,
        monthlyRent: rent,
        advanceDeposit: deposit,
        cycleMonths: 1,
        incrementYears: 1,
        incrementPercent: inc,
        incrementRuleText: `${inc}% every 1 yr`,
        nextIncrementRent: rent * (1 + inc / 100),
        electricityBill: 0,
        previousDues: 0,
        isPersonal: type === 'PERSONAL',
        isFlat: type === 'PERSONAL',
        isDeleted: false,
        dateJoined: new Date().toLocaleDateString('en-GB')
      };

      try {
        await fetch(`${FIREBASE_BASE}/tenants/${newId}.json`, {
          method: 'PUT',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify(newTenant)
        });

        allTenants.push(newTenant);
        closeModal('addTenantModal');
        updateMetrics();
        renderTenants();
        showToast('Naya Kirayedaar Safalta-purvak Jud Gaya! ✓');
      } catch (err) {
        console.error(err);
        alert('Error: ' + err.message);
      }
    }

    // Initialize on page load
    window.addEventListener('DOMContentLoaded', () => {
      refreshData();
    });
  </script>
</body>
</html>
'''

# Write to public/admin.html
target_dirs = ['/app/applet/public', '/app/applet/app/applet/public']
for d in target_dirs:
    if os.path.exists(d):
        p = os.path.join(d, 'admin.html')
        with open(p, 'w', encoding='utf-8') as f:
            f.write(html_content)
        print("Written to:", p)
