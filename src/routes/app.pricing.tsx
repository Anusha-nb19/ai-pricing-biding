import { createFileRoute } from "@tanstack/react-router";
import { useState } from "react";
import { PageHeader, KpiCard } from "@/components/PageHeader";
import { Button } from "@/components/ui/button";
import { Label } from "@/components/ui/label";
import {
  Select,
  SelectContent,
  SelectItem,
  SelectTrigger,
  SelectValue,
} from "@/components/ui/select";
import { Sparkles, RotateCcw } from "lucide-react";
import { historicalOrders } from "@/lib/mock-data";

export const Route = createFileRoute("/app/pricing")({
  component: PricingPage,
});

const fields = [
  { key: "customerType", label: "Customer Type", options: ["New Customer", "Regular Customer"] },
  { key: "ram", label: "RAM", options: ["8GB", "16GB", "32GB", "64GB"] },
  { key: "processor", label: "Processor", options: ["Intel i3", "Intel i5", "Intel i7", "Intel i9"] },
  { key: "storage", label: "Storage", options: ["256GB SSD", "512GB SSD", "1TB SSD", "2TB SSD"] },
  { key: "size", label: "Laptop Size", options: ["14 Inch", "15.6 Inch", "17 Inch"] },
  { key: "display", label: "Display Type", options: ["LCD", "IPS", "OLED"] },
  { key: "graphics", label: "Graphics", options: ["Integrated", "NVIDIA RTX 3050", "NVIDIA RTX 4060"] },
  { key: "battery", label: "Battery", options: ["4 Cell", "6 Cell", "8 Cell"] },
  { key: "os", label: "Operating System", options: ["Windows 11", "Linux", "Ubuntu"] },
  { key: "brand", label: "Brand", options: ["Dell", "HP", "Lenovo", "Asus", "Acer"] },
  { key: "warranty", label: "Warranty", options: ["1 Year", "2 Years", "3 Years"] },
];

function PricingPage() {
  const [values, setValues] = useState<Record<string, string>>({});
  const [result, setResult] = useState<null | {
    recommended: number;
    min: number;
    max: number;
    confidence: number;
  }>(null);

  const predict = () => {
    let base = 35000;
    const ramMap: Record<string, number> = { "8GB": 0, "16GB": 12000, "32GB": 28000, "64GB": 48000 };
    const cpuMap: Record<string, number> = { "Intel i3": 0, "Intel i5": 8000, "Intel i7": 18000, "Intel i9": 30000 };
    const storMap: Record<string, number> = { "256GB SSD": 0, "512GB SSD": 6000, "1TB SSD": 14000, "2TB SSD": 26000 };
    const gpuMap: Record<string, number> = { Integrated: 0, "NVIDIA RTX 3050": 14000, "NVIDIA RTX 4060": 28000 };
    base += ramMap[values.ram] ?? 0;
    base += cpuMap[values.processor] ?? 0;
    base += storMap[values.storage] ?? 0;
    base += gpuMap[values.graphics] ?? 0;
    if (values.customerType === "Regular Customer") base = Math.round(base * 0.93);
    const recommended = base;
    setResult({
      recommended,
      min: Math.round(recommended * 0.95),
      max: Math.round(recommended * 1.06),
      confidence: 88 + Math.floor(Math.random() * 8),
    });
  };

  const reset = () => {
    setValues({});
    setResult(null);
  };

  return (
    <div>
      <PageHeader
        title="Configuration Pricing"
        description="Build a laptop configuration and get an AI-recommended bid price."
      />

      <div className="rounded-xl border border-border bg-card p-6 shadow-sm">
        <div className="grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-3">
          {fields.map((f) => (
            <div key={f.key} className="space-y-1.5">
              <Label>{f.label}</Label>
              <Select
                value={values[f.key] ?? ""}
                onValueChange={(v) => setValues((p) => ({ ...p, [f.key]: v }))}
              >
                <SelectTrigger>
                  <SelectValue placeholder={`Select ${f.label}`} />
                </SelectTrigger>
                <SelectContent>
                  {f.options.map((o) => (
                    <SelectItem key={o} value={o}>{o}</SelectItem>
                  ))}
                </SelectContent>
              </Select>
            </div>
          ))}
        </div>
        <div className="mt-6 flex flex-wrap gap-3">
          <Button onClick={predict} className="gap-2">
            <Sparkles className="h-4 w-4" />
            Predict Price
          </Button>
          <Button variant="outline" onClick={reset} className="gap-2">
            <RotateCcw className="h-4 w-4" />
            Reset
          </Button>
        </div>
      </div>

      {result && (
        <>
          <div className="mt-6 grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-4">
            <KpiCard label="Recommended Price" value={`₹${result.recommended.toLocaleString("en-IN")}`} accent="primary" />
            <KpiCard label="Minimum Price" value={`₹${result.min.toLocaleString("en-IN")}`} accent="info" />
            <KpiCard label="Maximum Price" value={`₹${result.max.toLocaleString("en-IN")}`} accent="warning" />
            <KpiCard label="Confidence Score" value={`${result.confidence}%`} accent="success" />
          </div>

          <div className="mt-6 rounded-xl border border-border bg-card p-5 shadow-sm">
            <h3 className="mb-1 text-sm font-semibold text-foreground">Similar Orders</h3>
            <p className="mb-4 text-xs text-muted-foreground">
              Historical orders with comparable configurations.
            </p>
            <div className="overflow-x-auto">
              <table className="w-full text-sm">
                <thead className="border-b border-border text-left text-xs uppercase tracking-wider text-muted-foreground">
                  <tr>
                    <th className="py-2 pr-4">Order ID</th>
                    <th className="py-2 pr-4">Customer Type</th>
                    <th className="py-2 pr-4">Configuration Summary</th>
                    <th className="py-2 pr-4 text-right">Historical Price</th>
                  </tr>
                </thead>
                <tbody>
                  {historicalOrders.slice(0, 6).map((o) => (
                    <tr key={o.id} className="border-b border-border/50 last:border-0">
                      <td className="py-2.5 pr-4 font-mono text-xs">{o.id}</td>
                      <td className="py-2.5 pr-4">{o.customerType}</td>
                      <td className="py-2.5 pr-4 text-muted-foreground">
                        {o.brand} · {o.processor} · {o.ram} · {o.storage}
                      </td>
                      <td className="py-2.5 pr-4 text-right font-semibold">
                        ₹{o.price.toLocaleString("en-IN")}
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        </>
      )}
    </div>
  );
}