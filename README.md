# Passphrase Coach 
 
**1. The Client and the Problem**

Client: Nelsonville Senior Center, Cyber Safety Workshop

Older adults are losing record amounts of money to online fraud, and many are still following outdated password advice. The workshop leader wants a tool participants can use during class to check a passphrase and get friendly, current advice. The rules must follow the current NIST guidance, which favors long passphrases and screening against common passwords over complicated character rules.

---

**2. Why It Matters**

Passwords are important because they help protect people's personal information and online accounts. Weak passwords can make it easier for someone to guess a password and get into an account.

According to the National Institute of Standards and Technology (NIST), password length is an important factor in password strength. NIST also explains that using multiple words in a passphrase can be an effective way to create a longer password.

Source: NIST – Strength of Passwords

*https://pages.nist.gov/800-63-4/sp800-63b/passwords/*

Another reason this matters is the increase in online scams. According to AARP's report on FBI and FTC data, Americans reported losing more than $20.9 billion to internet crimes in 2025.

Source: AARP – FBI Report on Internet Crime Losses

*https://www.aarp.org/money/scams-fraud/fbi-ftc-report-2025-losses.html*

This shows why it is important for people to learn how to create stronger passphrases and protect their online accounts.

---

**3. What the Tool Does**

The Passphrase Coach will:

Ask users to enter a passphrase.

Check whether the passphrase meets the minimum length requirement.

Check for weak or common passphrases using its built-in sample data.

Give users helpful messages when their passphrase needs improvement.

Let users continue checking passphrases until they choose to quit.

---

**What It Will Not Do**

Prevent hackers from accessing company accounts.

Guarantee that a passphrase is completely secure.

Monitor company computers or networks.

Replace other security protections, such as multifactor authentication.



# Testing 


| Input | Output | Status |
| :---   |     :---:    |   ---: |
| Clicked the run button   |  Enter password  |   Works  |
| Entered the password with less than 15 characters| Your password is invalid try again | Works | 
| Enter password with more than 15 characters | Access granted | Works | 
| Enter a password with special characters| Has to be 15 chars for it work | Works | 



# Service Learning Reflection

**What problem does your tool solve**

With my tool, it helps older people know what their password isn't strong enough to use and it tells them when it's a good password 

**Who in the real world could use it?**

Anyone who has a computer and python installed 

**What did you learn about the people your tool is for while building it?**

While working on my project, I realized why so many people get frustrated when creating passwords. So I made a simple script to tell when a user has successfully made a password/passphrase that is suitable. 

**How does your project connect to cybersecurity or IT work in a real job?**

It helps  because password security is an important part of protecting computers, accounts, and personal information. In a real IT or cybersecurity job, professionals help users create secure passwords, protect accounts, and reduce the risk of unauthorized access. My tool demonstrates how a simple program can educate users and encourage safer security habits.

