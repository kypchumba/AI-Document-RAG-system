<script setup>
import { onMounted, ref } from 'vue'

import Chat from './components/Chat.vue'
import Results from './components/Results.vue'
import Upload from './components/Upload.vue'
import { fetchHealth, queryDocuments, uploadDocument } from './api'

const uploads = ref([])
const history = ref([])
const results = ref([])
const answer = ref('')
const health = ref({ indexed_chunks: 0, indexed_documents: 0 })
const loadingHealth = ref(true)

async function refreshHealth() {
  loadingHealth.value = true
  try {
    health.value = await fetchHealth()
  } finally {
    loadingHealth.value = false
  }
}

async function handleUpload(file) {
  const response = await uploadDocument(file)
  uploads.value.unshift(response)
  await refreshHealth()
}

async function handleAsk({ question, useLlm }) {
  const response = await queryDocuments(question, useLlm)
  answer.value = response.answer || ''
  results.value = response.results
  history.value.unshift({
    question: response.question,
    normalizedQuestion: response.normalized_question,
    answer: response.answer,
    results: response.results
  })
}

onMounted(refreshHealth)
</script>

<template>
  <main class="min-h-screen px-4 py-8 text-bone md:px-8">
    <section class="mx-auto max-w-6xl">
      <div class="mb-8 overflow-hidden rounded-[2rem] border border-white/10 bg-ember/90 shadow-soft">
        <div class="grid gap-6 px-6 py-8 md:grid-cols-[1.3fr_0.7fr] md:px-10">
          <div>
            <p class="mb-3 text-sm uppercase tracking-[0.35em] text-accent">Retrieval-Augmented Generation</p>
            <h1 class="font-display text-4xl leading-tight md:text-6xl">AI Document Knowledge Assistant</h1>
            <p class="mt-4 max-w-2xl text-lg text-bone/72">
              Upload PDFs or text files, index them into a semantic search pipeline, and ask grounded
              questions with typo-tolerant retrieval.
            </p>
          </div>

          <div class="glass-panel rounded-[1.5rem] border border-white/10 p-5">
            <p class="text-sm uppercase tracking-[0.2em] text-moss">System Status</p>
            <div class="mt-4 grid gap-4 sm:grid-cols-2">
              <div class="rounded-2xl bg-ink/70 p-4">
                <p class="text-sm text-bone/60">Indexed documents</p>
                <p class="mt-2 text-3xl font-semibold">{{ loadingHealth ? '...' : health.indexed_documents }}</p>
              </div>
              <div class="rounded-2xl bg-ink/70 p-4">
                <p class="text-sm text-bone/60">Indexed chunks</p>
                <p class="mt-2 text-3xl font-semibold">{{ loadingHealth ? '...' : health.indexed_chunks }}</p>
              </div>
            </div>
          </div>
        </div>
      </div>

      <div class="grid gap-6 lg:grid-cols-[0.9fr_1.1fr]">
        <Upload :uploads="uploads" @upload="handleUpload" />
        <Chat :history="history" @ask="handleAsk" />
      </div>

      <Results :results="results" :answer="answer" />
    </section>
  </main>
</template>
