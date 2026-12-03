<template>
  <Navbar />
  <div class="landing">

    <!-- Hero -->
    <section class="hero row g-4 align-items-center">
      <div class="col-lg-7">
        <h1 class="hero-title">Reserve a parking spot in seconds.<br />Pay only for the time you park.</h1>
        <p class="hero-text">
          See which lots have space right now, book a spot with your vehicle number, and release it
          when you drive out. You're billed by the hour, with no passes and nothing to pay upfront.
        </p>
        <div class="d-flex flex-wrap gap-2">
          <router-link to="/register" class="btn btn-custom btn-lg">Get started</router-link>
          <router-link to="/login" class="btn btn-outline-custom btn-lg">Log in</router-link>
        </div>
      </div>

      <div class="col-lg-5">
        <div class="panel">
          <div class="panel-head">
            <span class="fw-bold">Available now</span>
            <span class="live"><span class="dot"></span>Live</span>
          </div>

          <p v-if="lotsState === 'loading'" class="panel-msg">Loading lots…</p>
          <p v-else-if="lotsState === 'error'" class="panel-msg">Availability couldn't be loaded. Please refresh the page.</p>
          <p v-else-if="!lots.length" class="panel-msg">No parking lots are open right now.</p>

          <ul v-else class="lot-list">
            <li v-for="lot in lots" :key="lot.id">
              <div>
                <div class="fw-semibold">{{ lot.location_name }}</div>
                <div class="small text-muted">{{ lot.address }}</div>
              </div>
              <div class="text-end">
                <div class="small fw-semibold" :class="lot.available_spots ? 'text-success' : 'text-danger'">
                  {{ lot.available_spots ? `${lot.available_spots} of ${lot.total_spots} free` : 'Full' }}
                </div>
                <div class="small text-muted">₹{{ lot.price_per_hour }}/hr</div>
              </div>
            </li>
          </ul>

          <router-link v-if="lots.length" to="/login" class="panel-foot">
            Log in to book a spot <i class="bi bi-arrow-right"></i>
          </router-link>
        </div>
      </div>
    </section>

    <!-- How it works -->
    <section class="block">
      <h2 class="section-title">How it works</h2>
      <div class="row g-3 mt-1">
        <div class="col-md-4">
          <div class="step">
            <span class="step-num">1</span>
            <h3 class="step-title">Choose a lot</h3>
            <p>Compare locations, hourly rates and how many spots are free.</p>
          </div>
        </div>
        <div class="col-md-4">
          <div class="step">
            <span class="step-num">2</span>
            <h3 class="step-title">Park</h3>
            <p>Enter your vehicle number and a free spot in that lot is assigned to you.</p>
          </div>
        </div>
        <div class="col-md-4">
          <div class="step">
            <span class="step-num">3</span>
            <h3 class="step-title">Pay when you leave</h3>
            <p>Release the spot as you drive out. You pay for the exact time you were parked.</p>
            <div class="example">2 h 30 min at ₹40/hr = <strong>₹100.00</strong></div>
          </div>
        </div>
      </div>
    </section>

    <!-- For operators -->
    <section class="block">
      <div class="row g-4 align-items-center">
        <div class="col-lg-6">
          <p class="eyebrow">For parking lot operators</p>
          <h2 class="section-title">Run every lot from one dashboard</h2>
          <ul class="features">
            <li><i class="bi bi-plus-square"></i>Add a lot with its address, rate and capacity. The spots are created for you.</li>
            <li><i class="bi bi-grid-3x3-gap"></i>See every spot's status as it changes, and who is parked in each one.</li>
            <li><i class="bi bi-bar-chart"></i>Track occupancy and revenue per lot with built-in reports.</li>
            <li><i class="bi bi-file-earmark-arrow-down"></i>Browse the full parking history and export your customer list as CSV.</li>
          </ul>
          <router-link to="/login" class="btn btn-outline-custom">Operator login</router-link>
        </div>

        <div class="col-lg-6">
          <div v-if="previewLot" class="preview">
            <div class="preview-head">
              <span class="fw-bold">{{ previewLot.location_name }}</span>
              <span class="small text-muted">
                {{ previewLot.total_spots - previewLot.available_spots }} of {{ previewLot.total_spots }} occupied
              </span>
            </div>
            <div class="d-flex flex-wrap gap-1">
              <span v-for="(status, i) in previewLot.spots.slice(0, 40)" :key="i" class="spot" :class="status">
                {{ status[0].toUpperCase() }}
              </span>
            </div>
            <div class="legend small mt-3">
              <span><span class="spot available mini">A</span>Available</span>
              <span><span class="spot occupied mini">O</span>Occupied</span>
            </div>
          </div>
        </div>
      </div>
    </section>

    <footer class="foot">
      <span>© {{ year }} ParkEasy</span>
      <span>
        <router-link to="/login">Log in</router-link>
        <span class="mx-2">·</span>
        <router-link to="/register">Sign up</router-link>
      </span>
    </footer>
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
      year: new Date().getFullYear(),
    };
  },
  computed: {
    // The busiest lot makes the most useful preview of the operator view.
    previewLot() {
      if (!this.lots.length) return null;
      return [...this.lots].sort(
        (a, b) => (b.total_spots - b.available_spots) - (a.total_spots - a.available_spots)
      )[0];
    },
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
  padding: 1.5rem 0 3rem;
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
  max-width: 36rem;
  margin-bottom: 1.75rem;
  color: #374151;
}

.btn-custom {
  background-color: var(--navy);
  border: 1px solid var(--navy);
  color: #fff;
}
.btn-custom:hover {
  background-color: var(--steel);
  border-color: var(--steel);
  color: #fff;
}
.btn-outline-custom {
  background-color: #fff;
  border: 1px solid var(--navy);
  color: var(--navy);
}
.btn-outline-custom:hover {
  background-color: var(--tile-bg);
  color: var(--navy);
}

/* Availability panel */
.panel {
  border: 1px solid #d0d7e2;
  border-radius: 10px;
  box-shadow: 0 4px 14px rgba(12, 2, 71, 0.06);
  overflow: hidden;
}
.panel-head {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 0.8rem 1.1rem;
  background: var(--tile-bg);
  color: var(--tile-text);
}
.live {
  font-size: 0.8rem;
  color: #198754;
  font-weight: 600;
}
.dot {
  display: inline-block;
  width: 8px;
  height: 8px;
  border-radius: 50%;
  background: #198754;
  margin-right: 0.35rem;
}
.panel-msg {
  padding: 1rem 1.1rem;
  margin: 0;
  color: #6b7280;
}
.lot-list {
  list-style: none;
  padding: 0;
  margin: 0;
}
.lot-list li {
  display: flex;
  justify-content: space-between;
  gap: 1rem;
  padding: 0.75rem 1.1rem;
  border-top: 1px solid #eef1f5;
}
.panel-foot {
  display: block;
  padding: 0.75rem 1.1rem;
  border-top: 1px solid #eef1f5;
  font-weight: 600;
  color: var(--navy);
  text-decoration: none;
}
.panel-foot:hover {
  background: #f8fafc;
  color: var(--navy);
}

/* Sections */
.block {
  padding: 3rem 0 1rem;
  border-top: 1px solid #e5e7eb;
}
.section-title {
  font-size: 1.6rem;
  font-weight: 700;
  color: var(--navy);
  margin-bottom: 0.5rem;
}
.eyebrow {
  text-transform: uppercase;
  letter-spacing: 0.06em;
  font-size: 0.8rem;
  font-weight: 700;
  color: var(--steel);
  margin-bottom: 0.4rem;
}

.step {
  height: 100%;
  border: 1px solid #dee2e6;
  border-radius: 10px;
  padding: 1.25rem;
}
.step-num {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 32px;
  height: 32px;
  border-radius: 50%;
  background: var(--navy);
  color: #fff;
  font-weight: 700;
  margin-bottom: 0.75rem;
}
.step-title {
  font-size: 1.1rem;
  font-weight: 700;
  color: var(--steel);
}
.step p {
  margin-bottom: 0.75rem;
  color: #4b5563;
}
.example {
  background: var(--tile-bg);
  color: var(--tile-text);
  border-radius: 6px;
  padding: 0.45rem 0.75rem;
  font-size: 0.9rem;
}

.features {
  list-style: none;
  padding: 0;
  margin: 1rem 0 1.5rem;
}
.features li {
  display: flex;
  gap: 0.75rem;
  margin-bottom: 0.8rem;
  color: #374151;
}
.features i {
  color: var(--steel);
  font-size: 1.1rem;
}

/* Operator view preview, same look as the admin dashboard's spot buttons */
.preview {
  border: 1px solid #343a40;
  border-radius: 8px;
  padding: 1.25rem;
  box-shadow: 0 4px 14px rgba(12, 2, 71, 0.06);
}
.preview-head {
  display: flex;
  justify-content: space-between;
  align-items: center;
  background: var(--tile-bg);
  color: var(--tile-text);
  border-radius: 6px;
  padding: 0.5rem 0.75rem;
  margin-bottom: 1rem;
}
.spot {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 34px;
  height: 34px;
  border: 2px solid;
  border-radius: 4px;
  font-size: 0.8rem;
  font-weight: 700;
}
.spot.mini {
  width: 20px;
  height: 20px;
  font-size: 0.65rem;
  margin-right: 0.35rem;
  vertical-align: middle;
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
.legend {
  display: flex;
  gap: 1.25rem;
  color: #4b5563;
}

.foot {
  display: flex;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 0.5rem;
  margin-top: 3rem;
  padding-top: 1.25rem;
  border-top: 1px solid #e5e7eb;
  font-size: 0.9rem;
  color: #6b7280;
}
.foot a {
  color: var(--steel);
}

@media (max-width: 576px) {
  .landing {
    padding: 0.5rem;
    margin-left: -1rem;
    margin-right: -1rem;
  }
}
</style>
