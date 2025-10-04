<template>
  <div id="app">
    <Header />

    <main>
      <StockForm @stock-updated="refreshStocks" />
      <StockList ref="stockList" />
    </main>
  </div>
</template>

<script>
import Header from "./components/Header.vue";
import StockForm from "./components/StockForm.vue";
import StockList from "./components/StockList.vue";

export default {
  name: "App",
  components: {
    Header,
    StockForm,
    StockList
  },
  methods: {
    // method untuk refresh list stock setelah form update
    refreshStocks() {
      this.$refs.stockList.fetchStocks();
    }
  }
};
</script>

<style>
#app {
  max-width: 800px;
  margin: 0 auto;
  padding: 2rem;
  font-family: Arial, sans-serif;
}
main {
  margin-top: 2rem;
}
</style>
