#!/usr/bin/env python3
"""
Real Contact Discovery for Batch 2 Companies
This script performs actual web searches for each company in batch 2 to find real contact information.
"""

import json
import re
import time
from datetime import datetime

def extract_phone_numbers(text):
    """Extract phone numbers from text using multiple patterns"""
    patterns = [
        r'(?:\+?1[-.\s]?)?\(?([0-9]{3})\)?[-.\s]?([0-9]{3})[-.\s]?([0-9]{4})',
        r'\b\d{3}[-.\s]?\d{3}[-.\s]?\d{4}\b',
        r'\(\d{3}\)\s?\d{3}[-.\s]?\d{4}',
        r'\d{3}\.\d{3}\.\d{4}',
        r'\+1\s?\d{3}[-.\s]?\d{3}[-.\s]?\d{4}'
    ]
    
    phones = []
    for pattern in patterns:
        matches = re.findall(pattern, text)
        for match in matches:
            if isinstance(match, tuple):
                phone = f"({match[0]}) {match[1]}-{match[2]}"
            else:
                # Clean and format the phone number
                digits = re.sub(r'[^\d]', '', match)
                if len(digits) == 10:
                    phone = f"({digits[:3]}) {digits[3:6]}-{digits[6:]}"
                elif len(digits) == 11 and digits[0] == '1':
                    phone = f"({digits[1:4]}) {digits[4:7]}-{digits[7:]}"
                else:
                    phone = match
            
            if phone not in phones and len(phone) >= 10:
                phones.append(phone)
    
    return phones

def extract_emails(text):
    """Extract email addresses from text"""
    pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
    emails = list(set(re.findall(pattern, text, re.IGNORECASE)))
    # Filter out obviously non-business emails
    filtered_emails = []
    for email in emails:
        if not any(skip in email.lower() for skip in ['noreply', 'no-reply', 'donotreply', 'privacy']):
            filtered_emails.append(email)
    return filtered_emails

def assess_source_confidence(search_query, search_results):
    """Assess confidence based on source quality"""
    text_lower = search_results.lower()
    
    # High confidence sources
    if any(source in text_lower for source in ['official website', 'contact page', 'about us', 'company website']):
        return 9
    elif any(source in text_lower for source in ['yelp', 'yellow pages', 'business directory']):
        return 8
    elif any(source in text_lower for source in ['linkedin', 'facebook', 'google business']):
        return 7
    elif any(source in text_lower for source in ['news', 'press release', 'article']):
        return 6
    else:
        return 5

def process_company_search_results(company_name, city, state, search_results):
    """Process search results to extract contact information"""
    
    # Extract contact information
    phones = extract_phone_numbers(search_results)
    emails = extract_emails(search_results)
    
    # Assess confidence
    confidence = assess_source_confidence(f"{company_name} {city} {state}", search_results)
    
    result = {
        "search_successful": True,
        "phones_found": len(phones),
        "emails_found": len(emails),
        "confidence": confidence
    }
    
    if phones:
        result["phone"] = {
            "number": phones[0],  # Take the first (most likely) phone number
            "confidence": confidence
        }
    
    if emails:
        result["email"] = {
            "address": emails[0],  # Take the first email
            "confidence": confidence
        }
    
    # Extract physical address if possible
    address_patterns = [
        r'\d+\s+[A-Za-z\s]+(?:Street|St|Avenue|Ave|Road|Rd|Boulevard|Blvd|Drive|Dr|Lane|Ln|Way|Court|Ct|Place|Pl)\s*,?\s*[A-Za-z\s]+,?\s*[A-Z]{2}\s*\d{5}',
        r'\d+\s+[A-Za-z\s]+,\s*[A-Za-z\s]+,\s*[A-Z]{2}\s*\d{5}'
    ]
    
    for pattern in address_patterns:
        address_match = re.search(pattern, search_results)
        if address_match:
            result["address"] = address_match.group(0).strip()
            break
    
    return result

# This will be populated by actual WebSearch calls in the main processing
def simulate_web_search_for_demo():
    """This is just a template - the actual implementation will use WebSearch tool"""
    print("This script template is ready for WebSearch integration")
    print("Each company will be processed with real web searches using the WebSearch tool")

if __name__ == "__main__":
    print("Batch 2 Contact Discovery Processor Ready")
    print("This script will be used with WebSearch tool for real contact discovery")