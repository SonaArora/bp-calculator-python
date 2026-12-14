import http from 'k6/http';
import { check, sleep } from 'k6';

export const options = {
  stages: [
    { duration: '15s', target: 10 },
    { duration: '30s', target: 10 },
    { duration: '10s', target: 0 },
  ],
  thresholds: {
    http_req_failed: ['rate<0.01'],
    http_req_duration: ['p(95)<1500'],
  },
};

const BASE = __ENV.BASE_URL;

export default function () {
  const home = http.get(`${BASE}/`);
  check(home, { 'home page is 200': (r) => r.status === 200 });

  const token = home.html().find('input[name=csrfmiddlewaretoken]').val();
  const result = http.post(
    `${BASE}/`,
    { csrfmiddlewaretoken: token, systolic: '120', diastolic: '80' },
    { headers: { Referer: `${BASE}/` } },
  );
  check(result, {
    'submit is 200': (r) => r.status === 200,
    'shows category': (r) => r.body.includes('Pre-High Blood Pressure'),
  });

  sleep(1);
}
