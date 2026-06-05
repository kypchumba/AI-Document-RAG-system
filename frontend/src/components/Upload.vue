<script setup>
import { ref } from 'vue'

const emit = defineEmits(['upload'])
defineProps({
  uploads: {
    type: Array,
    default: () => []
  }
})

const file = ref(null)
const status = ref('')
const isUploading = ref(false)

async function submit() {
  if (!file.value) {
    status.value = 'Choose a PDF or TXT file first.'
    return
  }

  isUploading.value = true
  status.value = 'Indexing document...'
  try {
    await emit('upload', file.value)
    status.value = 'Document indexed successfully.'
    file.value = null
    const input = document.getElementById('upload-input')
    if (input) input.value = ''
  } catch (error) {
    status.value = error.response?.data?.detail || 'Upload failed.'
  } finally {
    isUploading.value = false
  }
}

function handleChange(event) {
  file.value = event.target.files?.[0] || null
  status.value = file.value ? `Selected ${file.value.name}` : ''
}
</script>

<template>
  <section class="glass-panel rounded-[2rem] border border-white/10 p-6 shadow-soft">
    <div class="flex items-start justify-between gap-4">
      <div>
        <p class="text-sm uppercase tracking-[0.2em] text-accent">Upload</p>
        <h2 class="mt-2 font-display text-3xl">Index your knowledge base</h2>
      </div>
      <span class="rounded-full bg-ink px-3 py-1 text-xs uppercase tracking-[0.15em] text-bone">PDF / TXT</span>
    </div>

    <label
      for="upload-input"
      class="mt-6 flex cursor-pointer flex-col items-center justify-center rounded-[1.5rem] border border-dashed border-bone/15 bg-ink/55 px-4 py-10 text-center transition hover:border-accent hover:bg-ink/70"
    >
      <span class="text-lg font-semibold">Drop a file here or click to browse</span>
      <span class="mt-2 text-sm text-bone/62">Semantic indexing will split text into chunks and store vector embeddings.</span>
      <input id="upload-input" class="hidden" type="file" accept=".pdf,.txt" @change="handleChange" />
    </label>

    <button
      class="mt-5 rounded-full bg-accent px-5 py-3 text-sm font-semibold uppercase tracking-[0.15em] text-ink transition hover:opacity-90 disabled:cursor-not-allowed disabled:opacity-50"
      :disabled="isUploading"
      @click="submit"
    >
      {{ isUploading ? 'Uploading...' : 'Upload Document' }}
    </button>

    <p class="mt-3 min-h-6 text-sm text-bone/70">{{ status }}</p>

    <div class="mt-6">
      <p class="text-sm uppercase tracking-[0.15em] text-moss">Recent uploads</p>
      <div v-if="uploads.length" class="mt-3 space-y-3">
        <article
          v-for="upload in uploads"
          :key="`${upload.document_id}-${upload.filename}`"
          class="rounded-2xl border border-white/8 bg-ink/45 p-4"
        >
          <div class="flex items-center justify-between gap-4">
            <div>
              <p class="font-semibold">{{ upload.filename }}</p>
              <p class="text-sm text-bone/60">{{ upload.message }}</p>
            </div>
            <span class="rounded-full bg-moss/10 px-3 py-1 text-sm text-moss">{{ upload.chunks_indexed }} chunks</span>
          </div>
        </article>
      </div>
      <p v-else class="mt-3 text-sm text-bone/58">No documents uploaded yet.</p>
    </div>
  </section>
</template>
