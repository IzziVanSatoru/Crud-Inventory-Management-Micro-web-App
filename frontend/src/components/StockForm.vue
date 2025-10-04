<template>
  <div class="stock-form">
    <h2>Tambah / Update Stock</h2>
    <form @submit.prevent="submitForm">
      <div>
        <label for="id">ID:</label>
        <input v-model="form.id" type="number" id="id" required />
      </div>
      <div>
        <label for="nama">Nama:</label>
        <input v-model="form.nama" type="text" id="nama" required />
      </div>
      <div>
        <label for="jumlah">Jumlah:</label>
        <input v-model="form.jumlah" type="number" id="jumlah" required />
      </div>
      <button type="submit">Simpan</button>
    </form>

    <p v-if="message" class="msg">{{ message }}</p>
  </div>
</template>

<script>
export default {
  name: "StockForm",
  data() {
    return {
      form: {
        id: "",
        nama: "",
        jumlah: ""
      },
      message: ""
    };
  },
  methods: {
    async submitForm() {
      try {
        // Request ke backend Flask
        const res = await fetch("http://127.0.0.1:5000/stock", {
          method: "POST",
          headers: {
            "Content-Type": "application/json"
          },
          body: JSON.stringify(this.form)
        });

        const data = await res.json();
        this.message = data.message;

        // Reset form
        this.form.id = "";
        this.form.nama = "";
        this.form.jumlah = "";
      } catch (err) {
        console.error(err);
        this.message = "Error: Gagal terhubung ke backend";
      }
    }
  }
};
</script>

<style scoped>
.stock-form {
  margin: 1rem 0;
  padding: 1rem;
  border: 1px solid #ccc;
  border-radius: 8px;
}
.stock-form label {
  display: block;
  margin-bottom: 0.2rem;
}
.stock-form input {
  margin-bottom: 1rem;
  width: 100%;
  padding: 0.5rem;
}
button {
  background-color: #42b983;
  color: white;
  border: none;
  padding: 0.6rem 1.2rem;
  border-radius: 4px;
  cursor: pointer;
}
button:hover {
  background-color: #36996d;
}
.msg {
  margin-top: 1rem;
  font-weight: bold;
}
</style>
