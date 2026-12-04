package com.prizmabrixx.gifz.web;
import jakarta.validation.Valid;import jakarta.validation.constraints.*;
public final class Requests {
 public record Design(@Size(max=32) String brand,@Size(max=38) String message,@Pattern(regexp="#[0-9a-fA-F]{6}") String color,@Pattern(regexp="#[0-9a-fA-F]{6}") String ink,@Pattern(regexp="kit|notebook|bottle|mug") String product){}
 public record Lead(@NotBlank @Size(max=120) String company,@NotBlank @Email @Size(max=180) String email,@Size(max=24) String phone,@Min(50) @Max(100000) int quantity,@NotBlank @Pattern(regexp="[0-9]{6}") String pin,@Size(max=2000) String notes,@NotBlank @Size(max=400) String selection,@Valid Design design,@Pattern(regexp="[0-9a-fA-F-]{36}") String logoId){}
 public record Login(@NotBlank @Size(max=100) String username,@NotBlank @Size(max=200) String password){}
}
