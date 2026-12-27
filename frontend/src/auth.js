import axios from 'axios'
import router from './router'
import { API } from './api'

const TOKEN_KEY = 'krishiconnect_token'

function goToLogin() {
  localStorage.removeItem('krishiconnect_user')
  router.push('/login')
}

// Send the login token with every API request
axios.interceptors.request.use(config => {
  const token = localStorage.getItem(TOKEN_KEY)
  if (token && config.url?.startsWith(API)) {
    config.headers.Authorization = `Bearer ${token}`
  }
  return config
})

axios.interceptors.response.use(
  response => {
    if (response.config.url === `${API}/auth/login` && response.data.token) {
      localStorage.setItem(TOKEN_KEY, response.data.token)
    }
    return response
  },
  error => {
    // Token missing or expired
    if (error.response?.status === 401 && router.currentRoute.value.path !== '/login') {
      goToLogin()
    }
    return Promise.reject(error)
  }
)

// Logging out leads to the login page, so forget the token there
router.afterEach(to => {
  if (to.path === '/login') localStorage.removeItem(TOKEN_KEY)
})
