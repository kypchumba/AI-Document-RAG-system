import axios from 'axios'

const api = axios.create({
  baseURL: 'http://127.0.0.1:8000'
})

export async function uploadDocument(file) {
  const formData = new FormData()
  formData.append('file', file)
  const { data } = await api.post('/upload', formData)
  return data
}

export async function queryDocuments(question, useLlm = false) {
  const { data } = await api.post('/query', {
    question,
    use_llm: useLlm
  })
  return data
}

export async function fetchHealth() {
  const { data } = await api.get('/health')
  return data
}
