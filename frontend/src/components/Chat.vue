<script setup>
import { ref } from 'vue'

const emit = defineEmits(['ask'])
defineProps({
  history: {
    type: Array,
    default: () => []
  }
})

const question = ref('')
const useLlm = ref(false)
const loading = ref(false)
const error = ref('')

async function submit() {
  if (!question.value.trim()) {
    error.value = 'Enter a question to search your documents.'
    return
  }

  loading.value = true
  error.value = ''
  try {
    await emit('ask', { question: question.value, useLlm: useLlm.value })
    question.value = ''
  } catch (err) {
    error.value = err.response?.data?.detail || 'Query failed.'
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <section class="glass-panel rounded-[2rem] border border-white/10 p-6 shadow-soft">
    <p class="text-sm uppercase tracking-[0.2em] text-accent">Ask</p>
    <h2 class="mt-2 font-display text-3xl">Query the indexed documents</h2>

    <div class="mt-6 rounded-[1.5rem] bg-ink/55 p-4">
      <textarea
        v-model="question"
        rows="4"
        class="w-full resize-none border-none bg-transparent text-base text-bone outline-none placeholder:text-bone/35"
        placeholder="Ask a grounded question like: what are the key findings from the uploaded report?"
      />

      <div class="mt-4 flex flex-col gap-3 sm:flex-row sm:items-center sm:justify-between">
        <label class="flex items-center gap-3 text-sm text-bone/75">
          <input v-model="useLlm" type="checkbox" class="h-4 w-4 rounded border-ink/20 text-accent focus:ring-accent" />
          Generate a synthesized answer with Flan-T5
        </label>

        <button
          class="rounded-full bg-accent px-5 py-3 text-sm font-semibold uppercase tracking-[0.15em] text-ink transition hover:opacity-90 disabled:cursor-not-allowed disabled:opacity-50"
          :disabled="loading"
          @click="submit"
        >
          {{ loading ? 'Searching...' : 'Ask Question' }}
        </button>
      </div>
      <p class="mt-3 min-h-6 text-sm text-red-600">{{ error }}</p>
    </div>

    <div class="mt-6">
      <p class="text-sm uppercase tracking-[0.15em] text-moss">Recent questions</p>
      <div v-if="history.length" class="mt-3 space-y-3">
        <article
          v-for="item in history"
          :key="`${item.question}-${item.normalizedQuestion}`"
          class="rounded-2xl border border-white/8 bg-ink/45 p-4"
        >
          <p class="font-semibold">{{ item.question }}</p>
          <p class="mt-1 text-sm text-bone/60">Normalized: {{ item.normalizedQuestion }}</p>
          <p v-if="item.answer" class="mt-3 text-sm text-bone/75">{{ item.answer }}</p>
        </article>
      </div>
      <p v-else class="mt-3 text-sm text-bone/58">Your query history will appear here.</p>
    </div>
  </section>
</template>
