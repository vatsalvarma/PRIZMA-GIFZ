package com.prizmabrixx.gifz.web;

import com.fasterxml.jackson.databind.JsonNode;
import com.fasterxml.jackson.databind.ObjectMapper;
import jakarta.validation.Valid;
import jakarta.validation.constraints.*;
import java.io.IOException;
import java.util.*;
import org.springframework.core.io.ClassPathResource;
import org.springframework.http.HttpStatus;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.server.ResponseStatusException;

/** Illustrative catalogue / server-authoritative provisional estimate; no checkout or payment. */
@RestController
@RequestMapping("/api/gifz/v31")
public class V31EstimateController {
    private final JsonNode catalogue;
    private final Map<String, JsonNode> products = new HashMap<>();
    public V31EstimateController(ObjectMapper mapper) throws IOException {
        try (var in = new ClassPathResource("catalog-v31.json").getInputStream()) {
            catalogue = mapper.readTree(in);
        }
        for (var p : catalogue.path("products")) products.put(p.path("id").asText(), p);
    }
    @GetMapping("/catalog") public JsonNode catalogue() { return catalogue.deepCopy(); }
    public record EstimateRequest(@NotNull @Min(50) @Max(100000) Integer quantity,
        @NotEmpty @Size(max=30) List<@NotBlank @Size(max=40) String> items) {}
    public record Line(String id,String name,long estimatedUnit,long estimatedTotal) {}
    public record Estimate(List<Line> lines,int quantity,long estimatedUnit,long estimatedSubtotal,
                           int minimumProductionDays,boolean supplierVerified,String terms) {}
    @PostMapping("/estimate") public Estimate estimate(@Valid @RequestBody EstimateRequest req) {
        if (new HashSet<>(req.items()).size() != req.items().size())
            throw new ResponseStatusException(HttpStatus.BAD_REQUEST,"Duplicate products");
        var lines = new ArrayList<Line>(); long total=0; int days=5;
        for (String id: req.items()) {
            JsonNode p=products.get(id);
            if(p==null||req.quantity()<p.path("moq").asInt())
                throw new ResponseStatusException(HttpStatus.BAD_REQUEST,"Unknown product or below product MOQ");
            long cost=p.path("cost").asLong(); long unit=(cost*100L+64L)/65L;
            total+=unit; days=Math.max(days,p.path("days").asInt());
            lines.add(new Line(id,p.path("name").asText(),unit,unit*req.quantity()));
        }
        return new Estimate(List.copyOf(lines),req.quantity(),total,total*req.quantity(),days,false,
            "Illustrative costs only. GST, freight and exceptional artwork excluded. Supplier confirmation required.");
    }
}
