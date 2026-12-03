<template>
  <Navbar />
  <div class="landing">

    <!-- What this is -->
    <section class="hero row g-4 align-items-center">
      <div class="col-lg-7">
        <h1 class="hero-title">Book a parking spot.<br />Pay only for the hours you park.</h1>
        <p class="hero-text">
          ParkEasy is a parking lot booking app with two sides. <strong>Admins</strong> set up lots and
          watch every spot fill up. <strong>Drivers</strong> pick a lot, get the first free spot, and are
          charged by the hour when they leave.
        </p>
        <div class="d-flex flex-wrap gap-2">
          <router-link to="/register" class="btn btn-custom">Create an account</router-link>
          <router-link to="/login" class="btn btn-outline-custom">Log in</router-link>
        </div>
      </div>

      <div class="col-lg-5">
        <div class="demo-box">
          <h2 class="h6 fw-bold mb-1">Try it without signing up</h2>
          <p class="small text-muted mb-3">One click logs you in with a demo account.</p>

          <button class="btn btn-custom w-100 mb-2 text-start" :disabled="!!loggingIn" @click="demoLogin('demo', 'demo123')">
            <i class="bi bi-car-front me-2"></i>{{ loggingIn === 'demo' ? 'Logging in…' : 'Open as a driver' }}
            <span class="creds">demo / demo123</span>
          </button>
          <button class="btn btn-outline-custom w-100 text-start" :disabled="!!loggingIn" @click="demoLogin('admin', 'admin123')">
            <i class="bi bi-building-gear me-2"></i>{{ loggingIn === 'admin' ? 'Logging in…' : 'Open as an admin' }}
            <span class="creds">admin / admin123</span>
          </button>

          <p v-if="demoError" class="small text-danger mt-2 mb-0">{{ demoError }}</p>
          <p class="small text-muted mt-3 mb-0">Demo data resets whenever the server restarts.</p>
        </div>
      </div>
    </section>

    <!-- Live lots -->
    <section class="block">
      <div class="d-flex flex-wrap justify-content-between align-items-end mb-3 gap-2">
        <div>
          <h2 class="section-title">Lots right now</h2>
          <p class="text-muted mb-0">
            Live from the database. Book a spot as the demo driver and you'll see it turn red here.
          </p>
        </div>
        <div class="legend small">
          <span><span class="spot available mini">A</span> Available</span>
          <span><span class="spot occupied mini">O</span> Occupied</span>
        </div>
      </div>

      <p v-if="lotsState === 'loading'" class="text-muted">Loading lots…</p>
      <p v-else-if="lotsState === 'error'" class="text-muted">Couldn't load lots. The server may be waking up, so try refreshing in a minute.</p>
      <p v-else-if="!lots.length" class="text-muted">No parking lots yet. Log in as the admin to add one.</p>

      <div v-else class="row g-3">
        <div v-for="lot in lots" :key="lot.id" class="col-md-6 col-xl-4">
          <div class="lot-card h-100">
            <div class="lot-name">{{ lot.location_name }}</div>
            <div class="d-flex justify-content-between small text-muted mb-2">
              <span>{{ lot.address }}</span>
              <span class="text-nowrap ms-2">₹{{ lot.price_per_hour }}/hr</span>
            </div>
            <div class="d-flex flex-wrap gap-1 mb-2">
              <span v-for="(status, i) in lot.spots.slice(0, MAX_SPOTS)" :key="i" class="spot" :class="status">
                {{ status[0].toUpperCase() }}
              </span>
              <span v-if="lot.spots.length > MAX_SPOTS" class="small text-muted align-self-center ms-1">
                +{{ lot.spots.length - MAX_SPOTS }} more
              </span>
            </div>
            <div class="small fw-semibold" :class="lot.available_spots ? 'text-success' : 'text-danger'">
              {{ lot.available_spots }} of {{ lot.total_spots }} free
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- How it works -->
    <section class="block">
      <h2 class="section-title mb-3">How it works</h2>
      <div class="row g-4">
        <div class="col-md-6">
          <div class="side-card h-100">
            <h3 class="side-title"><i class="bi bi-car-front me-2"></i>Driver</h3>
            <ol class="steps">
              <li>Register and log in.</li>
              <li>Pick a lot from the list and enter your vehicle number. The first free spot is yours.</li>
              <li>Release the spot when you leave. You pay for the time parked.</li>
              <li>See your history and how much you've spent at each lot.</li>
            </ol>
            <div class="example small">
              Parked 2 h 30 min at ₹40/hr → <strong>2.5 × ₹40 = ₹100.00</strong>
            </div>
          </div>
        </div>
        <div class="col-md-6">
          <div class="side-card h-100">
            <h3 class="side-title"><i class="bi bi-building-gear me-2"></i>Admin</h3>
            <ol class="steps">
              <li>Create a lot with an address, a price per hour and a number of spots. The spots are created automatically.</li>
              <li>Watch every spot's status, and open an occupied spot to see who parked there and when.</li>
              <li>Edit or remove lots. Spots that are in use can't be deleted.</li>
              <li>See occupancy and revenue charts, the full parking history, and the list of users, which you can export as CSV.</li>
            </ol>
          </div>
        </div>
      </div>
    </section>

    <!-- Tech -->
    <section class="block">
      <h2 class="section-title mb-3">How it's built</h2>
      <dl class="tech row mb-3">
        <dt class="col-sm-3">Frontend</dt>
        <dd class="col-sm-9">Vue 3, Vue Router, Vite, Bootstrap</dd>
        <dt class="col-sm-3">Backend</dt>
        <dd class="col-sm-9">Flask REST API, SQLAlchemy, SQLite</dd>
        <dt class="col-sm-3">Auth</dt>
        <dd class="col-sm-9">JWT tokens, with role checks on every admin and driver endpoint</dd>
        <dt class="col-sm-3">Caching</dt>
        <dd class="col-sm-9">Redis, cleared whenever a booking or lot changes</dd>
        <dt class="col-sm-3">Background jobs</dt>
        <dd class="col-sm-9">Celery: CSV export, plus daily reminder and monthly report emails on a schedule (Celery Beat)</dd>
        <dt class="col-sm-3">Charts</dt>
        <dd class="col-sm-9">Matplotlib, drawn on the server</dd>
        <dt class="col-sm-3">Deployment</dt>
        <dd class="col-sm-9">Docker, gunicorn, Render</dd>
      </dl>
      <a href="https://github.com/arya7113/parking_app--v2" target="_blank" rel="noopener" class="btn btn-outline-custom btn-sm">
        <i class="bi bi-github me-1"></i>Source on GitHub
      </a>
    </section>
  </div>
</template>

<script>
import Navbar from '@/components/main/Navbar.vue';
import { API_BASE_URL } from '@/config';

export default {
  name: 'HomePage',
  components: {
    Navbar,
  },
  data() {
    return {
      lots: [],
      lotsState: 'loading',
      loggingIn: null,
      demoError: '',
      MAX_SPOTS: 40,
    };
  },
  mounted() {
    localStorage.removeItem('token');
    localStorage.removeItem('user');
    this.fetchLots();
  },
  methods: {
    async fetchLots() {
      try {
        const res = await fetch(`${API_BASE_URL}/public/lots`);
        const body = await res.json();
        if (!res.ok || !body.success) throw new Error();
        this.lots = body.data;
        this.lotsState = 'ready';
      } catch {
        this.lotsState = 'error';
      }
    },
    async demoLogin(username, password) {
      this.loggingIn = username;
      this.demoError = '';
      try {
        const res = await fetch(`${API_BASE_URL}/login`, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ username, password }),
        });
        const body = await res.json();
        if (!res.ok || !body.success) throw new Error(body.message);
        localStorage.setItem('token', body.data.token);
        this.$router.push(body.data.user.role === 'admin' ? '/admin/dashboard' : '/user/dashboard');
      } catch (err) {
        this.demoError = err.message || 'Demo login failed. Try again in a moment.';
        this.loggingIn = null;
      }
    },
  },
};
</script>

<style scoped>
.landing {
  --navy: #0c0247;
  --steel: #173555;
  --tile-bg: #e7f1ff;
  --tile-text: #003366;
  text-align: left;
  color: #1f2a37;
  background: #fff;
  border-radius: 12px;
  padding: 1.5rem;
  margin-top: 3.5rem; /* clear the fixed navbar */
}

.hero {
  padding: 1.5rem 0 2.5rem;
  border-bottom: 1px solid #e5e7eb;
}
.hero-title {
  font-size: clamp(1.8rem, 3.5vw, 2.6rem);
  font-weight: 700;
  line-height: 1.2;
  color: var(--navy);
  margin-bottom: 1rem;
}
.hero-text {
  font-size: 1.1rem;
  max-width: 38rem;
  margin-bottom: 1.5rem;
}

.btn-custom {
  background-color: var(--navy);
  border: 1px solid var(--navy);
  color: #fff;
}
.btn-custom:hover:not(:disabled) {
  background-color: var(--steel);
  border-color: var(--steel);
  color: #fff;
}
.btn-outline-custom {
  background-color: #fff;
  border: 1px solid var(--navy);
  color: var(--navy);
}
.btn-outline-custom:hover:not(:disabled) {
  background-color: var(--tile-bg);
  color: var(--navy);
}

.demo-box {
  border: 1px solid #d0d7e2;
  border-radius: 8px;
  padding: 1.25rem;
  background: #f8fafc;
}
.creds {
  float: right;
  font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
  font-size: 0.85em;
  opacity: 0.8;
}

.block {
  padding: 2.5rem 0 0.5rem;
}
.section-title {
  font-size: 1.5rem;
  font-weight: 700;
  color: var(--navy);
  margin-bottom: 0.25rem;
}

.legend {
  display: flex;
  gap: 1rem;
  color: #4b5563;
}

.lot-card {
  border: 1px solid #343a40;
  border-radius: 6px;
  padding: 1rem;
  box-shadow: 0 1px 2px rgba(0, 0, 0, 0.06);
}
.lot-name {
  background-color: var(--tile-bg);
  color: var(--tile-text);
  border: 1px solid #dee2e6;
  border-radius: 6px;
  font-weight: 700;
  text-align: center;
  padding: 0.4rem;
  margin-bottom: 0.6rem;
}

/* Same look as the spot buttons on the admin dashboard, scaled down */
.spot {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 28px;
  height: 28px;
  border: 2px solid;
  border-radius: 4px;
  font-size: 0.75rem;
  font-weight: 700;
}
.spot.mini {
  width: 20px;
  height: 20px;
  font-size: 0.65rem;
  vertical-align: middle;
  margin-right: 0.25rem;
}
.spot.available {
  border-color: #198754;
  color: #198754;
}
.spot.occupied {
  border-color: #dc3545;
  color: #dc3545;
  background: #fdecee;
}

.side-card {
  border: 1px solid #dee2e6;
  border-radius: 8px;
  padding: 1.25rem;
}
.side-title {
  font-size: 1.1rem;
  font-weight: 700;
  color: var(--steel);
  margin-bottom: 0.75rem;
}
.steps {
  padding-left: 1.2rem;
  margin-bottom: 0.75rem;
}
.steps li {
  margin-bottom: 0.4rem;
}
.example {
  background: var(--tile-bg);
  color: var(--tile-text);
  border-radius: 6px;
  padding: 0.5rem 0.75rem;
}

.tech dt {
  font-weight: 600;
  color: var(--steel);
}
.tech dd {
  margin-bottom: 0.5rem;
}

@media (max-width: 576px) {
  .landing {
    padding: 0.5rem;
    margin-left: -1rem;
    margin-right: -1rem;
  }
}
</style>
