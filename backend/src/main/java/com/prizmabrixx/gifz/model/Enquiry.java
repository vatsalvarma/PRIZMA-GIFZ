package com.prizmabrixx.gifz.model;
import jakarta.persistence.*;import java.time.Instant;
@Entity @Table(name="enquiries") public class Enquiry {
 @Id public String reference;@Column(nullable=false,length=120) public String company;@Column(nullable=false,length=180) public String email;@Column(length=24) public String phone;@Column(nullable=false) public int quantity;@Column(nullable=false,length=6) public String pin;@Column(length=2000) public String notes;@Column(nullable=false,length=400) public String selection;@Column(length=1000) public String designJson;@Column(length=36) public String logoId;@Column(nullable=false) public Instant createdAt;
 protected Enquiry(){} public Enquiry(String reference){this.reference=reference;this.createdAt=Instant.now();}
}
