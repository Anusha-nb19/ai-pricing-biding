import { createFileRoute } from "@tanstack/react-router";
import { useMemo, useState } from "react";
import { PageHeader } from "@/components/PageHeader";
import { Input } from "@/components/ui/input";
import { Button } from "@/components/ui/button";
import {
  Select,
  SelectContent,
  SelectItem,
  SelectTrigger,
  SelectValue,
} from "@/components/ui/select";
import { Download, Search } from "lucide-react";
import { historicalOrders } from "@/lib/mock-data";

export const Route = createFileRoute("/app/orders")({
  component: OrdersPage,
});

const PAGE_SIZE = 8;

function OrdersPage() {
  const [query, setQuery] = useState("");
  const [brand, setBrand] = useState("all");
  const [page, setPage] = useState(1);

  const filtered = useMemo(() => {
    return historicalOrders.filter((o) => {
      const q = query.toLowerCase();
      const matches =
        !q ||
        o.id.toLowerCase().includes(q) ||
        o.brand.toLowerCase().includes(q) ||
        o.processor.toLowerCase().includes(q);
      const brandOk = brand === "all" || o.brand === brand;
      return matches && brandOk;
    });
  }, [query, brand]);

  const pages = Math.max(1, Math.ceil(filtered.length / PAGE_SIZE));
  const slice = filtered.slice((page - 1) * PAGE_SIZE, page * PAGE_SIZE);

  const exportCsv = () => {
    const header = ["Order ID", "Customer Type", "RAM", "Processor", "Storage", "Brand", "Price", "Date"];
    const rows = filtered.map((o) => [o.id, o.customerType, o.ram, o.processor, o.storage, o.brand, o.price, o.date]);
    const csv = [header, ...rows].map((r) => r.join(",")).join("\n");
    const blob = new Blob([csv], { type: "text/csv" });
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = "historical-orders.csv";
    a.click();
    URL.revokeObjectURL(url);
  };

  return (
    <div>
      <PageHeader title="Historical Orders" description="Browse, filter and export past orders." />
      <div className="rounded-xl border border-border bg-card shadow-sm">
        <div className="flex flex-wrap items-center gap-3 border-b border-border p-4">
          <div className="relative min-w-[200px] flex-1">
            <Search className="absolute left-3 top-1/2 h-4 w-4 -translate-y-1/2 text-muted-foreground" />
            <Input
              value={query}
              onChange={(e) => { setQuery(e.target.value); setPage(1); }}
              placeholder="Search by order ID, brand, processor..."
              className="pl-9"
            />
          </div>
          <Select value={brand} onValueChange={(v) => { setBrand(v); setPage(1); }}>
            <SelectTrigger className="w-44">
              <SelectValue placeholder="Filter brand" />
            </SelectTrigger>
            <SelectContent>
              <SelectItem value="all">All brands</SelectItem>
              {["Dell", "HP", "Lenovo", "Asus", "Acer"].map((b) => (
                <SelectItem key={b} value={b}>{b}</SelectItem>
              ))}
            </SelectContent>
          </Select>
          <Button onClick={exportCsv} variant="outline" className="gap-2">
            <Download className="h-4 w-4" />
            Export CSV
          </Button>
        </div>
        <div className="overflow-x-auto">
          <table className="w-full text-sm">
            <thead className="bg-muted/50 text-left text-xs uppercase tracking-wider text-muted-foreground">
              <tr>
                <th className="px-4 py-3">Order ID</th>
                <th className="px-4 py-3">Customer</th>
                <th className="px-4 py-3">RAM</th>
                <th className="px-4 py-3">Processor</th>
                <th className="px-4 py-3">Storage</th>
                <th className="px-4 py-3">Brand</th>
                <th className="px-4 py-3 text-right">Price</th>
                <th className="px-4 py-3">Date</th>
              </tr>
            </thead>
            <tbody>
              {slice.map((o) => (
                <tr key={o.id} className="border-t border-border hover:bg-accent/30">
                  <td className="px-4 py-3 font-mono text-xs">{o.id}</td>
                  <td className="px-4 py-3">
                    <span className={`rounded-full px-2 py-0.5 text-xs font-medium ${o.customerType === "Regular" ? "bg-emerald-100 text-emerald-700" : "bg-sky-100 text-sky-700"}`}>
                      {o.customerType}
                    </span>
                  </td>
                  <td className="px-4 py-3">{o.ram}</td>
                  <td className="px-4 py-3">{o.processor}</td>
                  <td className="px-4 py-3">{o.storage}</td>
                  <td className="px-4 py-3">{o.brand}</td>
                  <td className="px-4 py-3 text-right font-semibold">₹{o.price.toLocaleString("en-IN")}</td>
                  <td className="px-4 py-3 text-muted-foreground">{o.date}</td>
                </tr>
              ))}
              {slice.length === 0 && (
                <tr><td colSpan={8} className="px-4 py-10 text-center text-sm text-muted-foreground">No orders match your filters.</td></tr>
              )}
            </tbody>
          </table>
        </div>
        <div className="flex items-center justify-between border-t border-border p-4 text-sm">
          <div className="text-muted-foreground">Showing {slice.length} of {filtered.length} orders</div>
          <div className="flex items-center gap-2">
            <Button variant="outline" size="sm" onClick={() => setPage((p) => Math.max(1, p - 1))} disabled={page === 1}>Prev</Button>
            <span className="text-muted-foreground">Page {page} / {pages}</span>
            <Button variant="outline" size="sm" onClick={() => setPage((p) => Math.min(pages, p + 1))} disabled={page === pages}>Next</Button>
          </div>
        </div>
      </div>
    </div>
  );
}