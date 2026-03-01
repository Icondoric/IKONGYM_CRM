import api from '../../../core/api'

export const AuthService = {
    async login(email: string, password: string) {
        const formData = new URLSearchParams()
        formData.append('username', email)
        formData.append('password', password)

        // FastAPI's OAuth2PasswordRequestForm requires form-urlencoded format, not JSON
        const response = await api.post('/auth/login', formData, {
            headers: {
                'Content-Type': 'application/x-www-form-urlencoded'
            }
        })
        return response.data
    }
}
