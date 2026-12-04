package com.prizmabrixx.gifz.web;
import java.util.*;import org.slf4j.*;import org.springframework.http.*;import org.springframework.web.bind.MethodArgumentNotValidException;import org.springframework.web.bind.annotation.*;import org.springframework.web.multipart.MaxUploadSizeExceededException;import org.springframework.web.server.ResponseStatusException;
@RestControllerAdvice public class ApiErrors {private static final Logger log=LoggerFactory.getLogger(ApiErrors.class);
 @ExceptionHandler(MethodArgumentNotValidException.class) ResponseEntity<?> invalid(MethodArgumentNotValidException ex){Map<String,String> fields=new LinkedHashMap<>();ex.getBindingResult().getFieldErrors().forEach(e->fields.putIfAbsent(e.getField(),e.getDefaultMessage()));return ResponseEntity.badRequest().body(Map.of("error","Validation failed","fields",fields));}
 @ExceptionHandler({IllegalArgumentException.class,org.springframework.http.converter.HttpMessageNotReadableException.class}) ResponseEntity<?> bad(Exception ex){return ResponseEntity.badRequest().body(Map.of("error","Invalid request"));}
 @ExceptionHandler(MaxUploadSizeExceededException.class) ResponseEntity<?> big(){return ResponseEntity.status(413).body(Map.of("error","Image exceeds upload limit"));}
 @ExceptionHandler(ResponseStatusException.class) ResponseEntity<?> status(ResponseStatusException ex){return ResponseEntity.status(ex.getStatusCode()).body(Map.of("error",ex.getStatusCode().value()==401?"Invalid credentials":"Request failed"));}
 @ExceptionHandler(Exception.class) ResponseEntity<?> other(Exception ex){log.error("API request failed: {}",ex.getClass().getSimpleName());return ResponseEntity.internalServerError().body(Map.of("error","Request could not be completed"));}
}
