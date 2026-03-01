import { defineStore } from 'pinia'

export interface UserPayload {
    sub: string
    role: string
    full_name: string
}

function parseJwt(token: string): UserPayload | null {
    try {
        const base64Url = token.split('.')[1]
        const base64 = base64Url.replace(/-/g, '+').replace(/_/g, '/')
        const jsonPayload = decodeURIComponent(window.atob(base64).split('').map(function (c) {
            return '%' + ('00' + c.charCodeAt(0).toString(16)).slice(-2)
        }).join(''))
        return JSON.parse(jsonPayload)
    } catch (e) {
        return null
    }
}

export const useAuthStore = defineStore('auth', {
    state: (): { token: string | null, user: UserPayload | null, isAuthenticated: boolean } => {
        const token = localStorage.getItem('access_token') || null
        let user = null
        if (token) {
            user = parseJwt(token)
        }
        return {
            token,
            user,
            isAuthenticated: !!token,
        }
    },
    actions: {
        setToken(token: string) {
            this.token = token
            this.user = parseJwt(token)
            this.isAuthenticated = true
            localStorage.setItem('access_token', token)
        },
        logout() {
            this.token = null
            this.user = null
            this.isAuthenticated = false
            localStorage.removeItem('access_token')
        }
    }
})
