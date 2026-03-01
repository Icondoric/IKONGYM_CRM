import api from '../../../core/api'

export interface AccessResponse {
    granted: boolean
    client_name?: string
    message: string
    remaining_days?: number
}

export const AccessService = {
    async verifyDNI(dni: string) {
        const response = await api.post('/access/verify', { client_dni: dni })
        return response.data as AccessResponse
    }
}
