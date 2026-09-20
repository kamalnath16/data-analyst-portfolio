/* ==========================================================================
   KAMALNATH V - PORTFOLIO INTERACTIVE APPLICATION LOGIC
   Chart.js Visualizations, Multi-Project Filtering, SQL Inspector, Modals
   ========================================================================== */

document.addEventListener('DOMContentLoaded', () => {

    // 1. ANIMATED KPI COUNTERS
    const kpiElements = document.querySelectorAll('.kpi-value');
    let countersStarted = false;

    function startCounters() {
        kpiElements.forEach(counter => {
            const target = +counter.getAttribute('data-target');
            const duration = 2000;
            const stepTime = 30;
            const steps = duration / stepTime;
            const increment = target / steps;
            let current = 0;

            const timer = setInterval(() => {
                current += increment;
                if (current >= target) {
                    counter.innerText = target.toLocaleString();
                    clearInterval(timer);
                } else {
                    counter.innerText = Math.ceil(current).toLocaleString();
                }
            }, stepTime);
        });
    }

    const heroSection = document.querySelector('.hero-section');
    if (heroSection) {
        const observer = new IntersectionObserver((entries) => {
            if (entries[0].isIntersecting && !countersStarted) {
                countersStarted = true;
                startCounters();
            }
        }, { threshold: 0.2 });
        observer.observe(heroSection);
    }

    // 2. CHART.JS LIVE ANALYTICS LABORATORY
    const ctx = document.getElementById('retailAnalyticsChart')?.getContext('2d');
    let analyticsChart;

    const discountData = {
        labels: ['0-10%', '11-20%', '21-30%', '31-50%', '50%+'],
        datasets: [
            {
                label: 'Net Profit Margin (%)',
                data: [28.5, 18.2, 4.5, -28.4, -48.2],
                borderColor: '#00f2fe',
                backgroundColor: 'rgba(0, 242, 254, 0.15)',
                borderWidth: 3,
                fill: true,
                tension: 0.4,
                pointBackgroundColor: '#00f2fe',
                pointRadius: 6,
                pointHoverRadius: 9
            },
            {
                label: 'Sales Revenue ($K)',
                data: [450, 680, 520, 259, 110],
                borderColor: '#7928ca',
                backgroundColor: 'transparent',
                borderWidth: 2,
                borderDash: [5, 5],
                pointRadius: 4
            }
        ]
    };

    const regionData = {
        labels: ['West Region', 'East Region', 'South Region', 'Central Region'],
        datasets: [{
            label: 'Profit Margin (%)',
            data: [14.94, 12.40, 11.20, 7.92],
            backgroundColor: [
                'rgba(0, 242, 254, 0.8)',
                'rgba(121, 40, 202, 0.8)',
                'rgba(0, 223, 162, 0.8)',
                'rgba(255, 71, 87, 0.8)'
            ],
            borderColor: [
                '#00f2fe',
                '#7928ca',
                '#00dfa2',
                '#ff4757'
            ],
            borderWidth: 1.5,
            borderRadius: 6
        }]
    };

    if (ctx) {
        analyticsChart = new Chart(ctx, {
            type: 'line',
            data: discountData,
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        labels: { color: '#94a3b8', font: { family: 'Inter', size: 12 } }
                    },
                    tooltip: {
                        backgroundColor: '#0d1322',
                        titleColor: '#00f2fe',
                        bodyColor: '#f8fafc',
                        borderColor: 'rgba(0, 242, 254, 0.3)',
                        borderWidth: 1,
                        padding: 12
                    }
                },
                scales: {
                    x: { grid: { color: 'rgba(255, 255, 255, 0.05)' }, ticks: { color: '#94a3b8' } },
                    y: { grid: { color: 'rgba(255, 255, 255, 0.05)' }, ticks: { color: '#94a3b8' } }
                }
            }
        });
    }

    const btnDiscountView = document.getElementById('btn-discount-view');
    const btnRegionView = document.getElementById('btn-region-view');
    const chartInsightText = document.getElementById('chart-insight-text');

    if (btnDiscountView && btnRegionView) {
        btnDiscountView.addEventListener('click', () => {
            btnDiscountView.classList.add('active');
            btnRegionView.classList.remove('active');
            analyticsChart.config.type = 'line';
            analyticsChart.data = discountData;
            analyticsChart.update();
            chartInsightText.innerHTML = `<strong>Key Insight:</strong> Orders with discount > 31% generated $2.59L in sales but caused $1.25L net loss (-48% margin). Recommending a 20% discount cap recovers profitability.`;
        });

        btnRegionView.addEventListener('click', () => {
            btnRegionView.classList.add('active');
            btnDiscountView.classList.remove('active');
            analyticsChart.config.type = 'bar';
            analyticsChart.data = regionData;
            analyticsChart.update();
            chartInsightText.innerHTML = `<strong>Key Insight:</strong> West region leads with a <strong>14.94% profit margin</strong>, whereas Central region lags severely at <strong>7.92%</strong> despite high order volume (1,175 orders).`;
        });
    }

    // 3. CODE & QUERY INSPECTOR DATA
    const codeDataMap = {
        window: {
            filename: 'customer_profitability.sql',
            techTag: '<i class="fa-solid fa-database"></i> PostgreSQL',
            code: `-- 1. Customer Profitability Analysis using Window Functions
SELECT 
    customer_name,
    SUM(sales) AS total_revenue,
    SUM(profit) AS total_profit,
    RANK() OVER (ORDER BY SUM(sales) DESC) AS revenue_rank,
    RANK() OVER (ORDER BY SUM(profit) ASC) AS loss_rank
FROM retail_sales
GROUP BY customer_name
ORDER BY total_revenue DESC
LIMIT 10;
-- Insight: Identified top customer ($23,669) had a net loss of $1,787!`,
            takeaway: `<i class="fa-solid fa-lightbulb"></i> Proved that <strong>Revenue ≠ Profitability</strong>. High revenue accounts had heavy discount erosion resulting in negative profit margins.`
        },
        python: {
            filename: 'rfm_segmentation.py',
            techTag: '<i class="fa-brands fa-python"></i> Python 3.10',
            code: `# 2. Python RFM Quantile Scoring & Churn Risk Mapping
import pandas as pd

# Calculate RFM Scores (1 to 5) using Quintiles
rfm['R_score'] = pd.qcut(rfm['recency'], 5, labels=[5, 4, 3, 2, 1])
rfm['F_score'] = pd.qcut(rfm['frequency'].rank(method='first'), 5, labels=[1, 2, 3, 4, 5])
rfm['M_score'] = pd.qcut(rfm['monetary'], 5, labels=[1, 2, 3, 4, 5])

# Identify At-Risk High Value Segment
at_risk = rfm[(rfm['R_score'] <= 2) & (rfm['F_score'] >= 4)]
print(f"At-Risk Customers Count: {len(at_risk)}")
# Result: Flagged 320 high-value customers representing $85,400 revenue at risk.`,
            takeaway: `<i class="fa-solid fa-robot"></i> Automated customer churn detection using Python quantile scoring and K-means clustering to enable targeted re-engagement.`
        },
        finance: {
            filename: 'duplicate_vendor_audit.sql',
            techTag: '<i class="fa-solid fa-file-invoice-dollar"></i> Finance Audit SQL',
            code: `-- 3. Duplicate Vendor Invoice Audit & Fraud Detection
SELECT 
    vendor_name,
    invoice_amount,
    invoice_date,
    COUNT(*) AS duplicate_count,
    SUM(invoice_amount) AS total_flagged_amount
FROM vendor_invoices
GROUP BY vendor_name, invoice_amount, invoice_date
HAVING COUNT(*) > 1
ORDER BY total_flagged_amount DESC;
-- Result: Flagged $42,500 in duplicate vendor claims billed on identical dates.`,
            takeaway: `<i class="fa-solid fa-triangle-exclamation"></i> Identified <strong>$42,500 in duplicate billing claims</strong> across vendors, preventing unnecessary operational cash leakage.`
        }
    };

    const sqlTabs = document.querySelectorAll('.sql-tab');
    const editorFilename = document.getElementById('editor-filename');
    const codeContent = document.getElementById('code-content');
    const queryTakeaway = document.getElementById('query-takeaway');
    const currentTechTag = document.getElementById('current-tech-tag');
    const btnCopyCode = document.getElementById('btn-copy-code');

    sqlTabs.forEach(tab => {
        tab.addEventListener('click', () => {
            sqlTabs.forEach(t => t.classList.remove('active'));
            tab.classList.add('active');

            const queryKey = tab.getAttribute('data-query');
            const data = codeDataMap[queryKey];

            if (data) {
                editorFilename.innerText = data.filename;
                currentTechTag.innerHTML = data.techTag;
                codeContent.innerText = data.code;
                queryTakeaway.innerHTML = data.takeaway;
            }
        });
    });

    if (btnCopyCode) {
        btnCopyCode.addEventListener('click', () => {
            navigator.clipboard.writeText(codeContent.innerText).then(() => {
                btnCopyCode.innerHTML = `<i class="fa-solid fa-check"></i> Copied!`;
                setTimeout(() => {
                    btnCopyCode.innerHTML = `<i class="fa-regular fa-copy"></i> Copy`;
                }, 2000);
            });
        });
    }

    // 4. PROJECT FILTERING LOGIC
    const filterBtns = document.querySelectorAll('.filter-btn');
    const projectCards = document.querySelectorAll('.project-featured-card');

    filterBtns.forEach(btn => {
        btn.addEventListener('click', () => {
            filterBtns.forEach(b => b.classList.remove('active'));
            btn.classList.add('active');

            const filterValue = btn.getAttribute('data-filter');

            projectCards.forEach(card => {
                const category = card.getAttribute('data-category');
                if (filterValue === 'all' || category === filterValue) {
                    card.style.display = 'block';
                    card.style.opacity = '1';
                } else {
                    card.style.display = 'none';
                    card.style.opacity = '0';
                }
            });
        });
    });

    // 5. MODALS FOR ALL 3 PROJECTS
    const modalOpenBtns = document.querySelectorAll('.btn-open-modal');
    const modalCloses = document.querySelectorAll('.modal-close');
    const modalOverlays = document.querySelectorAll('.modal-overlay');

    modalOpenBtns.forEach(btn => {
        btn.addEventListener('click', () => {
            const targetModalId = btn.getAttribute('data-modal');
            const targetModal = document.getElementById(targetModalId);
            if (targetModal) targetModal.classList.add('active');
        });
    });

    modalCloses.forEach(closeBtn => {
        closeBtn.addEventListener('click', () => {
            modalOverlays.forEach(modal => modal.classList.remove('active'));
        });
    });

    modalOverlays.forEach(modal => {
        modal.addEventListener('click', (e) => {
            if (e.target === modal) modal.classList.remove('active');
        });
    });

    // 6. NAVIGATION & MOBILE TOGGLE
    const mobileToggle = document.getElementById('mobile-toggle');
    const navLinks = document.getElementById('nav-links');

    if (mobileToggle && navLinks) {
        mobileToggle.addEventListener('click', () => {
            navLinks.classList.toggle('mobile-active');
        });
    }

    const backToTop = document.getElementById('back-to-top');
    if (backToTop) {
        backToTop.addEventListener('click', () => {
            window.scrollTo({ top: 0, behavior: 'smooth' });
        });
    }

});
