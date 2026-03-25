<script setup>
defineProps({
  answer: {
    type: String,
    default: ''
  },
  results: {
    type: Array,
    default: () => []
  }
})

function highlightedText(text) {
  const escaped = text
    .replaceAll('&', '&amp;')
    .replaceAll('<', '&lt;')
    .replaceAll('>', '&gt;')

  return escaped
    .replace(/(finding|summary|result|key|document|report)/gi, '<mark class="bg-accent/20 px-1">$1</mark>')
}
</script>

<template>
  <section class="mt-6 glass-panel rounded-[2rem] border border-white/70 p-6 shadow-soft">
    <div class="flex items-start justify-between gap-4">
      <div>
        <p class="text-sm uppercase tracking-[0.2em] text-accent">Results</p>
        <h2 class="mt-2 font-display text-3xl">Retrieved context</h2>
      </div>
      <span class="rounded-full bg-sand px-3 py-1 text-sm text-ink/70">{{ results.length }} matches</span>
    </div>

    <div v-if="answer" class="mt-6 rounded-[1.5rem] bg-ink p-5 text-white">
      <p class="text-sm uppercase tracking-[0.15em] text-white/60">Generated answer</p>
      <p class="mt-3 text-base leading-7">{{ answer }}</p>
    </div>

    <div v-if="results.length" class="mt-6 grid gap-4">
      <article
        v-for="result in results"
        :key="result.chunk_id"
        class="rounded-[1.5rem] border border-ink/10 bg-white p-5"
      >
        <div class="flex flex-col gap-2 sm:flex-row sm:items-center sm:justify-between">
          <div>
            <p class="font-semibold">{{ result.filename }}</p>
            <p class="text-sm text-ink/60">Chunk #{{ result.chunk_id }} from document {{ result.document_id }}</p>
          </div>
          <span class="rounded-full bg-moss/10 px-3 py-1 text-sm text-moss">Score {{ result.score }}</span>
        </div>
        <p class="mt-4 leading-7 text-ink/80" v-html="highlightedText(result.text)"></p>
      </article>
    </div>

    <p v-else class="mt-6 text-sm text-ink/60">Upload a document and ask a question to see semantic matches here.</p>
  </section>
</template>
