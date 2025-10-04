<template>
  <div class="stock-list">
    <h2>Daftar Stock</h2>

    <button @click="fetchStocks">Refresh</button>

    <ul v-if="stocks.length > 0">
      <li v-for="(item, index) in stocks" :key="index">
        <strong>ID:</strong> {{ item.id }} |
        <strong>Nama:</strong> {{ item.nama }} |
        <strong>Jumlah:</strong> {{ item.jumlah }}
        <button class="delete-btn" @click="deleteStock(item.id)">Hapus</button>
      </li>
    </ul>

    <p v-else>Belum ada data stock</p>
  </div>
</template>

<script>
export default {
  name: "StockList",
  data() {
    return {
      stocks: []
    };
  },
  methods: {
    async fetchStocks() {
      try {
        const res = await fetch("http://127.0.0.1:5000/stock");
        const data = await res.json();
        this.stocks = data;
      } catch (err) {
        console.error(err);
        this.stocks = [];
      }
    },
    async deleteStock(id) {
      try {
        const res = await fetch(`http://127.0.0.1:5000/stock/${id}`, {
          method: "POST",
          headers: {
            "Content-Type": "application/json"
          },
          body: JSON.stringify({ hapus: true })
        });
        const result = await res.json();
        console.log(result);
        this.fetchStocks(); // refresh list setelah hapus
      } catch (err) {
        console.error(err);
      }
    }
  },
  mounted() {
    this.fetchStocks();
  }
};
</script>

<style scoped>
.stock-list {
  margin-top: 2rem;
  padding: 1rem;
  border: 1px solid #ddd;
  border-radius: 8px;
}
button {
  margin: 0.2rem;
  background-color: #42b983;
  color: white;
  border: none;
  padding: 0.4rem 0.8rem;
  border-radius: 4px;
  cursor: pointer;
}
button:hover {
  background-color: #36996d;
}
.delete-btn {
  background-color: #e74c3c;
}
.delete-btn:hover {
  background-color: #c0392b;
}
ul {
  list-style: none;
  padding: 0;
}
li {
  padding: 0.5rem;
  border-bottom: 1px solid #eee;
}
</style>
