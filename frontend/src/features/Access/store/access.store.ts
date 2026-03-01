import { defineStore } from 'pinia'
import { AccessService, type AccessResponse } from '../services/access.service'

export const useAccessStore = defineStore('access', {
    state: () => ({
        lastVerification: null as AccessResponse | null,
        isLoading: false,
        error: null as string | null
    }),
    actions: {
        async verify(dni: string) {
            if (!dni) return
            this.isLoading = true
            this.error = null
            this.lastVerification = null
            try {
                const response = await AccessService.verifyDNI(dni)
                this.lastVerification = response
            } catch (err: any) {
                if (err.response && err.response.data && err.response.data.detail) {
                    this.error = 'Error de validación del servidor: ' + err.response.data.detail
                } else {
                    this.error = 'Error al verificar el DNI con el servidor.'
                }
            } finally {
                this.isLoading = false
            }
        },
        clearVerification() {
            this.lastVerification = null
            this.error = null
        }
    }
})
