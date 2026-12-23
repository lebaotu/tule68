makeLesson("S218", {
  "scripts": [
    [
      0,
      [
        "flag"
      ],
      [
        "set",
        "Khóa",
        0
      ],
      [
        "set",
        "Thẻ",
        4
      ],
      [
        "set",
        "Hàng",
        0
      ],
      [
        "go",
        -30,
        10
      ],
      [
        "say",
        "Kéo thẻ"
      ]
    ],
    [
      0,
      [
        "click"
      ],
      [
        "if",
        [
          "=",
          [
            "var",
            "Khóa"
          ],
          0
        ],
        [
          [
            "set",
            "Khóa",
            1
          ],
          [
            "send",
            "Ghép"
          ]
        ]
      ]
    ],
    [
      0,
      [
        "receive",
        "Ghép"
      ],
      [
        "repeat",
        3,
        [
          [
            "add",
            "Hàng",
            [
              "var",
              "Thẻ"
            ]
          ],
          [
            "dx",
            24
          ]
        ]
      ],
      [
        "set",
        "Tổng",
        [
          "var",
          "Hàng"
        ]
      ],
      [
        "either",
        [
          "=",
          [
            "var",
            "Tổng"
          ],
          [
            "×",
            [
              "var",
              "Thẻ"
            ],
            3
          ]
        ],
        [
          [
            "send",
            "Đọc"
          ]
        ],
        [
          [
            "say",
            "Thiếu hàng"
          ]
        ]
      ]
    ],
    [
      1,
      [
        "receive",
        "Đọc"
      ],
      [
        "say",
        "Tổng 12"
      ]
    ]
  ],
  "vars": [
    "Khóa",
    "Thẻ",
    "Hàng",
    "Tổng"
  ],
  "lists": {},
  "hiddenVars": [
    "Khóa"
  ],
  "bugs": [
    {
      "path": [
        2,
        2
      ],
      "kind": "variable",
      "wrong": [
        "repeat",
        2,
        [
          [
            "add",
            "Hàng",
            [
              "var",
              "Thẻ"
            ]
          ],
          [
            "dx",
            24
          ]
        ]
      ]
    }
  ],
  "count": 1,
  "tests": {
    "x": 42,
    "y": 10,
    "startX": -30,
    "Thẻ": 4,
    "Hàng": 12,
    "Tổng": 12,
    "Khóa": 1,
    "say": "Tổng 12"
  },
  "hint": "Thiếu một hàng:Đổi số lần lặp từ 3 thành 2.",
  "positions": [
    [
      -30,
      10
    ],
    [
      110,
      30
    ]
  ],
  "upright": true,
  "sizes": [
    36,
    36
  ],
  "layers": [
    2,
    1
  ],
  "round": {
    "mode": "click",
    "target": 0,
    "taps": 2,
    "guide": "Bấm Thẻ số. Ghép ba hàng, mỗi hàng bằng đúng số trên thẻ, rồi nhân ba để kiểm tổng. Thỏ đọc khi ba hàng khớp.",
    "call": "Thỏ đọc tổng ba hàng",
    "alt": 4
  }
});
