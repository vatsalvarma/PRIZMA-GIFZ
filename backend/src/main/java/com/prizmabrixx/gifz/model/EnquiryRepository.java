package com.prizmabrixx.gifz.model;
import org.springframework.data.jpa.repository.JpaRepository;import org.springframework.data.domain.*;
public interface EnquiryRepository extends JpaRepository<Enquiry,String>{Page<Enquiry> findByCompanyContainingIgnoreCaseOrEmailContainingIgnoreCase(String company,String email,Pageable page);}
